import { useEffect, useState } from 'react'
import { getRule, getCities, checkEligibility, rs } from '../api.js'

export default function ApplyForm({ form, setForm, onResult }) {
  const [rule, setRule] = useState(null)
  const [cities, setCities] = useState([])
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  // load the current threshold and city list from Flask when the page opens
  useEffect(() => {
    getRule().then(setRule).catch((e) => setError(e.message))
    getCities().then(setCities).catch(() => {})
  }, [])

  const update = (field) => (e) => setForm({ ...form, [field]: e.target.value })

  async function submit(e) {
    e.preventDefault()
    setError('')
    if (!form.name.trim()) return setError('Please enter your name.')
    if (form.income === '' || Number(form.income) < 0) return setError('Please enter a valid monthly income.')
    if (!form.city) return setError('Please select your city.')
    setLoading(true)
    try {
      onResult(await checkEligibility({ ...form, income: Number(form.income) }))
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="two-col">
      <form className="card form-card" onSubmit={submit}>
        <div className="eyebrow">Step 1 of 2</div>
        <h2>Your details</h2>
        <div className="grid2">
          <div><label>Full name</label>
            <input value={form.name} onChange={update('name')} placeholder="e.g. Afifah Sheikh" /></div>
          <div><label>Monthly income (Rs)</label>
            <input type="number" min="0" value={form.income} onChange={update('income')} placeholder="e.g. 20000" /></div>
          <div><label>Case type</label>
            <div className="toggle">
              {['civil', 'criminal'].map((c) => (
                <button type="button" key={c} className={form.category === c ? 'on' : ''}
                        onClick={() => setForm({ ...form, category: c })}>
                  {c[0].toUpperCase() + c.slice(1)}
                </button>
              ))}
            </div></div>
          <div><label>City</label>
            <select value={form.city} onChange={update('city')}>
              <option value="">Select your city</option>
              {cities.map((c) => <option key={c}>{c}</option>)}
            </select></div>
          <div className="full"><label>Describe your problem briefly</label>
            <textarea rows="3" value={form.description} onChange={update('description')}
                      placeholder="e.g. Landlord is refusing to return my security deposit." /></div>
        </div>
        {error && <div className="alert error">{error}</div>}
        <div className="form-foot">
          <span className="muted small">🔒 Your information is only visible to you and the lawyer you choose.</span>
          <button className="btn" disabled={loading}>{loading ? 'Checking…' : 'Check eligibility →'}</button>
        </div>
      </form>
      <aside className="side">
        <div className="card rule-card">
          <div className="eyebrow gold">Current rule</div>
          <div className="big">{rule ? rs(rule.threshold) : '…'}</div>
          <p>Monthly income must be <b>below</b> this to qualify. Set by the administrator per government policy.</p>
          {rule && <div className="tiny">Rule #{rule.ruleId} · effective since {rule.effectiveDate}</div>}
        </div>
        <div className="card pad">
          <div className="step-title">What happens next</div>
          <p className="muted small lh">✓ Eligible: you'll see lawyers for your case type in your city.<br />
            ✕ Not eligible: you'll see why, and the process stops.</p>
        </div>
      </aside>
    </section>
  )
}
