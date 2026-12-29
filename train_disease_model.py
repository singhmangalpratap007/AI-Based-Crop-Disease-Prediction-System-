"""
Plant Disease Detection — Training Script
==========================================
Run this in Google Colab (free GPU, Python 3.12 compatible):
  1. Go to https://colab.research.google.com
  2. Runtime → Change runtime type → T4 GPU
  3. Paste this entire file into a cell and run it
  4. Download the two output files:
       - disease_model.onnx        (~15 MB)
       - disease_classes.json      (< 1 KB)
  5. Place both files in this folder (d:/crop/crop-backend/)
  6. Restart the FastAPI server

Why Colab?
  TensorFlow requires Python ≤ 3.12.
  Your local environment is Python 3.14, so TF cannot be installed here.
  Colab gives you a free T4 GPU and the right Python version.
"""

# ── Install extra dependency for ONNX export ──────────────────────────────────
# (TensorFlow and tensorflow-datasets are pre-installed on Colab)
# !pip install -q tf2onnx tensorflow-datasets

import os
import json
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint, ReduceLROnPlateau
import tensorflow_datasets as tfds
import tf2onnx

# ── Hyper-parameters ──────────────────────────────────────────────────────────
IMG_SIZE   = 224
BATCH_SIZE = 32
EPOCHS     = 15   # phase-1 : frozen base
FT_EPOCHS  = 8    # phase-2 : fine-tune top layers
SEED       = 42

tf.random.set_seed(SEED)
np.random.seed(SEED)

# ── Dataset ───────────────────────────────────────────────────────────────────
print("Loading PlantVillage dataset (auto-downloads ~820 MB on first run) …")

(raw_train, raw_val, raw_test), info = tfds.load(
    "plant_village",
    split=["train[:80%]", "train[80%:90%]", "train[90%:]"],
    with_info=True,
    as_supervised=True,
    shuffle_files=True,
)

num_classes = info.features["label"].num_classes
class_names = [info.features["label"].int2str(i) for i in range(num_classes)]

print(f"  Classes : {num_classes}")
print(f"  First 4 : {class_names[:4]}")

with open("disease_classes.json", "w") as f:
    json.dump(class_names, f, indent=2)
print("  Saved → disease_classes.json")

# ── Preprocessing / augmentation ──────────────────────────────────────────────
aug = tf.keras.Sequential([
    layers.RandomFlip("horizontal_and_vertical"),
    layers.RandomRotation(0.25),
    layers.RandomZoom(0.15),
    layers.RandomContrast(0.1),
], name="augmentation")


def preprocess(image, label):
    image = tf.image.resize(image, [IMG_SIZE, IMG_SIZE])
    image = tf.keras.applications.mobilenet_v2.preprocess_input(tf.cast(image, tf.float32))
    return image, label


def preprocess_aug(image, label):
    image, label = preprocess(image, label)
    image = aug(image, training=True)
    return image, label


AUTOTUNE = tf.data.AUTOTUNE

train_ds = (raw_train.map(preprocess_aug, num_parallel_calls=AUTOTUNE)
            .shuffle(2000, seed=SEED).batch(BATCH_SIZE).prefetch(AUTOTUNE))
val_ds   = (raw_val.map(preprocess,     num_parallel_calls=AUTOTUNE)
            .batch(BATCH_SIZE).prefetch(AUTOTUNE))
test_ds  = (raw_test.map(preprocess,    num_parallel_calls=AUTOTUNE)
            .batch(BATCH_SIZE).prefetch(AUTOTUNE))

# ── Model ─────────────────────────────────────────────────────────────────────
print("\nBuilding MobileNetV2 model …")

base = MobileNetV2(input_shape=(IMG_SIZE, IMG_SIZE, 3), include_top=False, weights="imagenet")
base.trainable = False

inputs  = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3), name="input")
x       = base(inputs, training=False)
x       = layers.GlobalAveragePooling2D()(x)
x       = layers.Dense(512, activation="relu")(x)
x       = layers.Dropout(0.4)(x)
x       = layers.Dense(256, activation="relu")(x)
x       = layers.Dropout(0.2)(x)
outputs = layers.Dense(num_classes, activation="softmax", name="output")(x)

model = tf.keras.Model(inputs, outputs, name="plant_disease_mobilenetv2")
model.summary(line_length=80)

cbs = [
    EarlyStopping(patience=4, restore_best_weights=True, monitor="val_accuracy"),
    ModelCheckpoint("best.keras", save_best_only=True, monitor="val_accuracy"),
    ReduceLROnPlateau(factor=0.5, patience=2, min_lr=1e-6, monitor="val_loss"),
]

# ── Phase 1: head only ────────────────────────────────────────────────────────
print("\n── Phase 1: training classification head ──")
model.compile(optimizer=tf.keras.optimizers.Adam(1e-3),
              loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(train_ds, validation_data=val_ds, epochs=EPOCHS, callbacks=cbs)

# ── Phase 2: fine-tune top 40 base layers ─────────────────────────────────────
print("\n── Phase 2: fine-tuning top 40 base layers ──")
base.trainable = True
for layer in base.layers[:-40]:
    layer.trainable = False

model.compile(optimizer=tf.keras.optimizers.Adam(1e-4),
              loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(train_ds, validation_data=val_ds, epochs=FT_EPOCHS, callbacks=cbs)

# ── Evaluate ──────────────────────────────────────────────────────────────────
print("\nEvaluating on held-out test set …")
_, acc = model.evaluate(test_ds, verbose=1)
print(f"  Test accuracy : {acc * 100:.2f}%")

# ── Export to ONNX ────────────────────────────────────────────────────────────
print("\nConverting to ONNX …")
input_spec = (tf.TensorSpec((None, IMG_SIZE, IMG_SIZE, 3), tf.float32, name="input"),)
model_proto, _ = tf2onnx.convert.from_keras(model, input_signature=input_spec, opset=13)

with open("disease_model.onnx", "wb") as f:
    f.write(model_proto.SerializeToString())

size_mb = os.path.getsize("disease_model.onnx") / 1024 / 1024
print(f"  Saved → disease_model.onnx  ({size_mb:.1f} MB)")
print("\n✓ Done! Download disease_model.onnx and disease_classes.json to your backend folder.")