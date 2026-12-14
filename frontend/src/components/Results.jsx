import { useState } from 'react'
import LawyerCard from './LawyerCard.jsx'
import { sendReferral, rs } from '../api.js'

const cap = (s) => s[0].toUpperCase() + s.slice(1)

export default function Results({ result, applicant, onEdit, onHome }) {
  const [selectedId, setSelectedId] = useState(null)
  const { eligible, income, rule, category, city, lawyers } = result

  // Feature 1 result: NOT eligible -> stop here (FR-22)
  if (!eligible) {
    return (
      <section className="center">
        <div className="card verdict">
          <div className="icon-circle bad">✕</div>
          <h2>You are not eligible for legal aid</h2>
          <p className="muted">Legal aid is only available when monthly income is below the threshold. Lawyer matching has been stopped.</p>
          <div className="compare">
            <div className="box bad-box"><span>Your income</span><strong>{rs(income)}</strong></div>
            <div className="ge">≥</div>
            <div className="box"><span>Threshold</span><strong>{rs(rule.threshold)}</strong></div>
          </div>
          <div className="row-center">
            <button className="btn ghost" onClick={onEdit}>← Edit my details</button>
            <button className="btn" onClick={onHome}>Back to home</button>
          </div>
        </div>
      </section>
    )
  }

  async function select(lawyer) {
    await sendReferral(applicant, lawyer.id)
    setSelectedId(lawyer.id)
  }

  return (
    <section className="results">
      <div className="card banner ok">
        <div className="icon-circle good">✓</div>
        <div className="grow">
          <div className="banner-title">You are eligible for legal aid</div>
          <div className="muted small">Your income {rs(income)} is below the threshold of {rs(rule.threshold)}.</div>
        </div>
        <span className="pill white-pill">Step 2 of 2</span>
      </div>

      {lawyers.length === 0 ? (
        // FR-28: clear message when no lawyer matches
        <div className="card empty">
          <div className="empty-icon">🔍</div>
          <h2>No available {category} lawyer in {city} right now</h2>
          <p className="muted">All matching lawyers are either busy or don't handle this case type in your city. Please check again later.</p>
          <div className="row-center">
            <button className="btn ghost" onClick={onEdit}>Try another city</button>
            <button className="btn" onClick={onHome}>Back to home</button>
          </div>
        </div>
      ) : (
        <>
          <div className="list-head">
            <div>
              <h2>{lawyers.length} {category} lawyer{lawyers.length > 1 ? 's' : ''} in {city}</h2>
              <div className="muted small">Ranked by lowest caseload → most experience → lowest fees</div>
            </div>
            <div className="muted small">Unavailable lawyers are hidden</div>
          </div>
          {selectedId && (
            <div className="alert success">Referral request sent. The lawyer will review it and respond.</div>
          )}
          <div className="lawyer-list">
            {lawyers.map((l, i) => (
              <LawyerCard key={l.id} lawyer={l} rank={i + 1}
                          selected={selectedId === l.id} onSelect={() => select(l)} />
            ))}
          </div>
        </>
      )}
    </section>
  )
}
