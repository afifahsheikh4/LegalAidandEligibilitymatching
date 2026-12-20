import { useEffect, useState } from 'react'
import { adminLogin, adminLawyers, getRule, updateThreshold, setAvailability, rs } from '../api.js'

export default function Admin({ pin, setPin }) {
  const [pinInput, setPinInput] = useState('')
  const [error, setError] = useState('')
  const [rule, setRule] = useState(null)
  const [lawyers, setLawyers] = useState([])
  const [newThreshold, setNewThreshold] = useState('')
  const [saved, setSaved] = useState(false)

  useEffect(() => {
    if (!pin) return
    getRule().then(setRule)
    adminLawyers(pin).then(setLawyers)
  }, [pin])

  async function login(e) {
    e.preventDefault()
    setError('')
    try { await adminLogin(pinInput); setPin(pinInput) }
    catch (err) { setError(err.message) }
  }

  async function save(e) {
    e.preventDefault()
    setError(''); setSaved(false)
    if (!(Number(newThreshold) > 0)) return setError('Threshold must be a positive number.')
    try {
      setRule(await updateThreshold(pin, Number(newThreshold)))
      setNewThreshold(''); setSaved(true)
    } catch (err) { setError(err.message) }
  }

  // Feature 3: admin marks a lawyer as available or busy
  async function toggle(lawyer) {
    setError('')
    try {
      const updated = await setAvailability(pin, lawyer.id, !lawyer.available)
      setLawyers((list) => list.map((l) => (l.id === updated.id ? updated : l)))
    } catch (err) { setError(err.message) }
  }

  // FR-32: only authorized users can do admin tasks
  if (!pin) {
    return (
      <section className="center">
        <form className="card login" onSubmit={login}>
          <div className="eyebrow">Administrator</div>
          <h2>Admin sign in</h2>
          <p className="muted small">Only authorized staff can change eligibility policy.</p>
          <label>PIN</label>
          <input type="password" value={pinInput} onChange={(e) => setPinInput(e.target.value)} placeholder="Enter admin PIN" />
          {error && <div className="alert error">{error}</div>}
          <button className="btn full-btn">Sign in</button>
          <div className="tiny muted">Demo PIN: 1234</div>
        </form>
      </section>
    )
  }

  const available = lawyers.filter((l) => l.available).length
  return (
    <section className="two-col admin">
      <form className="card form-card" onSubmit={save}>
        <div className="eyebrow">Policy settings</div>
        <h2>Income threshold</h2>
        <p className="muted small">Change this when government legal aid policy changes. No code changes needed.</p>
        {rule && (
          <div className="current">
            <span className="muted tiny">Current threshold</span>
            <strong>{rs(rule.threshold)}</strong>
            <span className="muted tiny">Rule #{rule.ruleId} · since {rule.effectiveDate}</span>
          </div>
        )}
        <label>New threshold (Rs / month)</label>
        <div className="inline">
          <input type="number" min="1" value={newThreshold} onChange={(e) => setNewThreshold(e.target.value)} placeholder="e.g. 60000" />
          <button className="btn">Update rule</button>
        </div>
        {error && <div className="alert error">{error}</div>}
        {saved && <div className="alert success">✓ Threshold updated. New checks use it immediately.</div>}
      </form>
      <div className="card form-card">
        <div className="list-head tight"><h2>Lawyers</h2><span className="muted small">{lawyers.length} total · {available} available</span></div>
        <p className="muted small">Mark a lawyer busy or available. Matching uses the change immediately.</p>
        <div className="table-wrap">
          <table>
            <thead><tr><th>Name</th><th>Type</th><th>City</th><th>Cases</th><th>Status</th><th></th></tr></thead>
            <tbody>
              {lawyers.map((l) => (
                <tr key={l.id}>
                  <td>{l.name}</td><td className="cap">{l.specialization}</td><td>{l.location}</td><td>{l.activeCaseload}</td>
                  <td><span className={`pill ${l.available ? 'ok-pill' : 'bad-pill'}`}>{l.available ? 'Available' : 'Busy'}</span></td>
                  <td><button type="button" className="btn ghost sm" onClick={() => toggle(l)}>{l.available ? 'Mark busy' : 'Mark available'}</button></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  )
}
