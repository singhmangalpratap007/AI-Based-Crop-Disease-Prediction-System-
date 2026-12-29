import { useEffect, useRef, useState } from 'react'
import './App.css'

const crops = ['Tomato', 'Potato', 'Corn / Maize', 'Rice', 'Cotton', 'Wheat']
const allowedImageTypes = ['image/jpeg', 'image/png', 'image/webp']
const diseaseApiUrl = 'http://localhost:8000/predict-disease'

function LeafMark() {
  return (
    <svg viewBox="0 0 40 40" aria-hidden="true">
      <path d="M31.8 7.6C19 7.5 9.1 11.6 8.4 21.1c-.4 5.3 3.5 9.1 8.5 8.8 9.6-.6 14.3-11.2 14.9-22.3Z" />
      <path d="M8.8 33c3.5-7.5 8.8-12.4 16.4-16.6" />
    </svg>
  )
}

function UploadIcon() {
  return (
    <svg viewBox="0 0 32 32" aria-hidden="true">
      <path d="M16 21V5m0 0-6 6m6-6 6 6M6 19v7h20v-7" />
    </svg>
  )
}

function CameraIcon() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="M4 7.5h3l1.5-2h7l1.5 2h3A1.5 1.5 0 0 1 21.5 9v9a1.5 1.5 0 0 1-1.5 1.5H4A1.5 1.5 0 0 1 2.5 18V9A1.5 1.5 0 0 1 4 7.5Z" />
      <circle cx="12" cy="13.5" r="3.5" />
    </svg>
  )
}

function SparkleIcon() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="m12 2 1.9 6.1L20 10l-6.1 1.9L12 18l-1.9-6.1L4 10l6.1-1.9L12 2Zm7 13 .9 2.1L22 18l-2.1.9L19 21l-.9-2.1L16 18l2.1-.9L19 15Z" />
    </svg>
  )
}

function App() {
  const [crop, setCrop] = useState('')
  const [image, setImage] = useState(null)
  const [previewUrl, setPreviewUrl] = useState('')
  const [message, setMessage] = useState('')
  const [result, setResult] = useState(null)
  const [isAnalyzing, setIsAnalyzing] = useState(false)
  const fileInputRef = useRef(null)
  const cameraInputRef = useRef(null)

  useEffect(() => {
    return () => {
      if (previewUrl) URL.revokeObjectURL(previewUrl)
    }
  }, [previewUrl])

  function chooseImage(file) {
    if (!file) return

    if (!allowedImageTypes.includes(file.type)) {
      setMessage('Choose a JPG, PNG, or WEBP image to continue.')
      return
    }

    setImage(file)
    setPreviewUrl(URL.createObjectURL(file))
    setMessage('')
    setResult(null)
  }

  function handleDrop(event) {
    event.preventDefault()
    chooseImage(event.dataTransfer.files[0])
  }

  async function analyzeImage() {
    if (!crop || !image || isAnalyzing) return

    setMessage('')
    setResult(null)
    setIsAnalyzing(true)

    const formData = new FormData()
    formData.append('file', image)

    try {
      const response = await fetch(diseaseApiUrl, {
        method: 'POST',
        body: formData,
      })
      const data = await response.json()

      if (!response.ok) {
        throw new Error(
          typeof data.detail === 'string'
            ? data.detail
            : `Disease analysis failed (${response.status}).`,
        )
      }

      setResult(data)
    } catch (error) {
      setMessage(
        error instanceof Error
          ? error.message
          : 'Unable to analyze this image. Please try again.',
      )
    } finally {
      setIsAnalyzing(false)
    }
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <a className="brand" href="#" aria-label="Verdant home">
          <span className="brand-mark"><LeafMark /></span>
          <span>verdant<span className="brand-period">.</span></span>
        </a>
        <span className="topbar-note"><span className="status-dot" /> Plant health, made clearer</span>
      </header>

      <main>
        <section className="intro" aria-labelledby="page-title">
          <div className="eyebrow"><span className="eyebrow-line" /> SMART CROP CARE</div>
          <h1 id="page-title">Plant Disease<br /><span>Detection</span></h1>
          <p className="intro-copy">
            A healthier harvest starts with a closer look. Share a clear photo of
            a leaf and choose your crop to get started.
          </p>
        </section>

        <section className="workspace" aria-label="Plant image analysis form">
          <div className="form-panel">
            <div className="step-heading">
              <span className="step-number">01</span>
              <div>
                <h2>Tell us about your plant</h2>
                <p>Choose the crop you want to check.</p>
              </div>
            </div>

            <label className="field-label" htmlFor="crop-select">CROP TYPE</label>
            <div className="select-wrap">
              <select
                id="crop-select"
                value={crop}
                onChange={(event) => {
                  setCrop(event.target.value)
                  setMessage('')
                  setResult(null)
                }}
              >
                <option value="" disabled>Select a crop</option>
                {crops.map((cropName) => (
                  <option value={cropName} key={cropName}>{cropName}</option>
                ))}
              </select>
              <svg viewBox="0 0 20 20" aria-hidden="true"><path d="m5 7.5 5 5 5-5" /></svg>
            </div>

            <div className="step-heading upload-heading">
              <span className="step-number">02</span>
              <div>
                <h2>Add a leaf photo</h2>
                <p>Use a clear, well-lit image for the best results.</p>
              </div>
            </div>

            <div
              className={`upload-zone${image ? ' has-image' : ''}`}
              onDragOver={(event) => event.preventDefault()}
              onDrop={handleDrop}
            >
              {previewUrl ? (
                <div className="preview-wrap">
                  <img className="image-preview" src={previewUrl} alt="Selected leaf preview" />
                  <button
                    className="remove-image"
                    type="button"
                    onClick={() => {
                      setImage(null)
                      setPreviewUrl('')
                      setMessage('')
                      setResult(null)
                    }}
                    aria-label="Remove selected image"
                  >
                    &times;
                  </button>
                  <div className="preview-caption">
                    <span className="preview-check">✓</span>
                    <span className="file-name">{image.name}</span>
                  </div>
                </div>
              ) : (
                <>
                  <span className="upload-icon"><UploadIcon /></span>
                  <p className="upload-title">Drop your image here</p>
                  <p className="upload-subtitle">or choose how you’d like to add one</p>
                </>
              )}
              <input
                ref={fileInputRef}
                className="visually-hidden"
                type="file"
                accept="image/jpeg,image/png,image/webp"
                onChange={(event) => {
                  chooseImage(event.target.files[0])
                  event.target.value = ''
                }}
                aria-label="Browse for a leaf image"
              />
              <input
                ref={cameraInputRef}
                className="visually-hidden"
                type="file"
                accept="image/jpeg,image/png,image/webp"
                capture="environment"
                onChange={(event) => {
                  chooseImage(event.target.files[0])
                  event.target.value = ''
                }}
                aria-label="Take a photo of a leaf"
              />
              {!image && <p className="file-hint">JPG, PNG or WEBP</p>}
            </div>

            <div className="image-actions">
              <button className="secondary-button" type="button" onClick={() => fileInputRef.current?.click()}>
                <UploadIcon />
                Browse files
              </button>
              <button className="secondary-button" type="button" onClick={() => cameraInputRef.current?.click()}>
                <CameraIcon />
                Take photo
              </button>
            </div>

            <button
              className="analyze-button"
              type="button"
              onClick={analyzeImage}
              disabled={!crop || !image || isAnalyzing}
            >
              <SparkleIcon />
              {isAnalyzing ? 'Analyzing…' : 'Analyze for Disease'}
              <span className="button-arrow" aria-hidden="true">→</span>
            </button>
            {message && <p className="form-message" role="status">{message}</p>}
            {result && (
              <section className="result-card" aria-live="polite" aria-labelledby="result-title">
                <div className="result-heading">
                  <div>
                    <span className="result-kicker">
                      {result.isHealthy ? 'Healthy plant' : 'Disease detected'}
                    </span>
                    <h2 id="result-title">{result.disease}</h2>
                  </div>
                  <span className="result-confidence">{result.confidence}%</span>
                </div>
                <p className="result-description">{result.description}</p>
                {['causes', 'treatment', 'prevention'].map((key) => (
                  result[key]?.length > 0 && (
                    <div className="result-section" key={key}>
                      <h3>{key[0].toUpperCase() + key.slice(1)}</h3>
                      <ul>
                        {result[key].map((item) => <li key={item}>{item}</li>)}
                      </ul>
                    </div>
                  )
                ))}
              </section>
            )}
            <p className="privacy-note"><span aria-hidden="true">⌑</span> Your image is sent to the local API for analysis.</p>
          </div>

          <aside className="side-panel">
            <div className="side-art" aria-hidden="true">
              <div className="sun-disc" />
              <div className="art-orbit orbit-one" />
              <div className="art-orbit orbit-two" />
              <div className="plant-stem" />
              <div className="plant-leaf leaf-one" />
              <div className="plant-leaf leaf-two" />
              <div className="plant-leaf leaf-three" />
              <div className="plant-leaf leaf-four" />
              <div className="plant-pot"><span /></div>
              <span className="art-sparkle sparkle-one">✳</span>
              <span className="art-sparkle sparkle-two">✦</span>
            </div>
            <div className="side-copy">
              <span className="side-kicker">A LITTLE CARE GOES A LONG WAY</span>
              <h2>Every leaf has<br />a story to tell.</h2>
              <p>Look for spots, discoloration, or unusual patterns. A close-up photo helps bring the details into focus.</p>
            </div>
            <div className="tip-card">
              <span className="tip-icon"><SparkleIcon /></span>
              <p><strong>Photo tip</strong><br />Use natural light and keep the leaf in focus.</p>
            </div>
          </aside>
        </section>

        <footer className="page-footer">
          <span>GROW WITH CONFIDENCE</span>
          <span>One leaf at a time <span aria-hidden="true">✳</span></span>
        </footer>
      </main>
    </div>
  )
}

export default App
