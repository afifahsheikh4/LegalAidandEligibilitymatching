import { rs } from '../api.js'

const initials = (name) => name.split(' ').map((p) => p[0]).join('').slice(0, 2)

export default function LawyerCard({ lawyer, rank, selected, onSelect }) {
  const best = rank === 1
  return (
    <div className={`card lawyer ${best ? 'best' : ''}`}>
      <div className={`rank ${best ? 'gold' : ''}`}>#{rank}</div>
      <div className="avatar">{initials(lawyer.name)}</div>
      <div className="lawyer-info">
        <div className="lawyer-name">{lawyer.name} {best && <span className="pill gold-pill">Best match</span>}</div>
        <div className="muted small">{lawyer.specialization[0].toUpperCase() + lawyer.specialization.slice(1)} · {lawyer.location}</div>
      </div>
      <div className="metric"><strong>{lawyer.activeCaseload}</strong><span>active cases</span></div>
      <div className="metric"><strong>{lawyer.experienceYears} yrs</strong><span>experience</span></div>
      <div className="metric"><strong>{rs(lawyer.fees)}</strong><span>fees</span></div>
      {selected
        ? <span className="pill ok-pill">✓ Request sent</span>
        : <button className={`btn sm ${best ? '' : 'ghost'}`} onClick={onSelect}>Select</button>}
    </div>
  )
}
