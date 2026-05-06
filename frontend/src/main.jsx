import React, { useState } from 'react'
import { createRoot } from 'react-dom/client'
import { Upload, FileSearch, Download, Sparkles, CheckCircle, AlertTriangle } from 'lucide-react'
import './styles.css'

const API = 'http://127.0.0.1:8000'

function App() {
  const [jobTitle, setJobTitle] = useState('Python Data Analyst')
  const [jobDescription, setJobDescription] = useState('We are hiring a Python Data Analyst with strong Python, SQL, Pandas, NumPy, Excel, Power BI, data analysis, machine learning basics, scikit-learn, FastAPI and Git knowledge.')
  const [skills, setSkills] = useState('python, sql, pandas, numpy, scikit-learn, machine learning, data analysis, excel, power bi, fastapi, git')
  const [threshold, setThreshold] = useState(60)
  const [files, setFiles] = useState([])
  const [results, setResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState('')

  async function screenSample() {
    setLoading(true); setMessage('')
    try {
      const res = await fetch(`${API}/screen/sample`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ job_title: jobTitle, job_description: jobDescription, required_skills: skills.split(',').map(s => s.trim()).filter(Boolean), threshold: Number(threshold) })
      })
      const data = await res.json()
      if (!res.ok) throw new Error(data.detail || 'Screening failed')
      setResults(data.results || [])
      setMessage(`Screened ${data.total} sample resumes successfully.`)
    } catch (err) { setMessage(err.message) }
    finally { setLoading(false) }
  }

  async function screenUploads() {
    if (!files.length) { setMessage('Please select at least one resume file.'); return }
    setLoading(true); setMessage('')
    const form = new FormData()
    form.append('job_title', jobTitle)
    form.append('job_description', jobDescription)
    form.append('required_skills', skills)
    form.append('threshold', threshold)
    files.forEach(file => form.append('files', file))
    try {
      const res = await fetch(`${API}/screen/upload`, { method: 'POST', body: form })
      const data = await res.json()
      if (!res.ok) throw new Error(data.detail || 'Upload screening failed')
      setResults(data.results || [])
      setMessage(`Screened ${data.total} uploaded resumes successfully.`)
    } catch (err) { setMessage(err.message) }
    finally { setLoading(false) }
  }

  const shortlisted = results.filter(r => r.status === 'Shortlisted').length
  const avgScore = results.length ? (results.reduce((a, b) => a + b.score, 0) / results.length).toFixed(1) : '0.0'

  return <main className="page">
    <section className="hero">
      <div>
        <p className="eyebrow"><Sparkles size={16}/> HR Tech + NLP Project</p>
        <h1>Automated Resume Screening Tool</h1>
        <p className="subtitle">Upload resumes, compare them with a job description, calculate scores, and generate shortlist-ready ranking reports.</p>
      </div>
      <div className="stats">
        <Stat label="Total Resumes" value={results.length}/>
        <Stat label="Shortlisted" value={shortlisted}/>
        <Stat label="Avg Score" value={avgScore}/>
      </div>
    </section>

    <section className="grid">
      <div className="card form-card">
        <h2><FileSearch size={20}/> Job Requirement</h2>
        <label>Job Title</label>
        <input value={jobTitle} onChange={e => setJobTitle(e.target.value)} />
        <label>Job Description</label>
        <textarea rows="7" value={jobDescription} onChange={e => setJobDescription(e.target.value)} />
        <label>Required Skills (comma separated)</label>
        <textarea rows="3" value={skills} onChange={e => setSkills(e.target.value)} />
        <label>Shortlist Threshold: {threshold}%</label>
        <input type="range" min="0" max="100" value={threshold} onChange={e => setThreshold(e.target.value)} />
        <div className="actions">
          <button onClick={screenSample} disabled={loading}>{loading ? 'Processing...' : 'Screen Sample Resumes'}</button>
        </div>
      </div>

      <div className="card upload-card">
        <h2><Upload size={20}/> Upload Resumes</h2>
        <p className="muted">Supported files: .txt, .pdf, .docx</p>
        <input className="file-input" type="file" multiple accept=".txt,.pdf,.docx" onChange={e => setFiles(Array.from(e.target.files))}/>
        <div className="file-list">
          {files.length ? files.map(f => <span key={f.name}>{f.name}</span>) : <span>No files selected</span>}
        </div>
        <button className="secondary" onClick={screenUploads} disabled={loading}>{loading ? 'Processing...' : 'Screen Uploaded Resumes'}</button>
        <a className="download" href={`${API}/report/download?name=screening_report.csv`} target="_blank"><Download size={16}/> Download Last CSV Report</a>
        {message && <p className="message">{message}</p>}
      </div>
    </section>

    <section className="card results-card">
      <h2>Candidate Ranking</h2>
      <div className="table-wrap">
        <table>
          <thead><tr><th>Rank</th><th>Candidate</th><th>Score</th><th>Similarity</th><th>Skills</th><th>Status</th></tr></thead>
          <tbody>
            {results.map(row => <tr key={row.file_name}>
              <td>#{row.rank}</td>
              <td><strong>{row.candidate_name}</strong><br/><span>{row.file_name}</span></td>
              <td><div className="score">{row.score}%</div></td>
              <td>{row.similarity_score}%</td>
              <td><span className="chips">{row.matched_skills?.join(', ') || 'No strong match'}</span><br/><small>Missing: {row.missing_skills?.join(', ') || 'None'}</small></td>
              <td className={row.status === 'Shortlisted' ? 'ok' : 'warn'}>{row.status === 'Shortlisted' ? <CheckCircle size={16}/> : <AlertTriangle size={16}/>} {row.status}</td>
            </tr>)}
            {!results.length && <tr><td colSpan="6" className="empty">Run sample screening or upload resumes to see ranking results.</td></tr>}
          </tbody>
        </table>
      </div>
    </section>
  </main>
}

function Stat({label, value}) { return <div className="stat"><strong>{value}</strong><span>{label}</span></div> }

createRoot(document.getElementById('root')).render(<App />)
