const steps = [
  ['Tell us about you', 'Income, case type, city, short description'],
  ['Instant eligibility check', 'Compared with the current income threshold'],
  ['Ranked lawyer matches', 'Sorted by caseload, experience and fees'],
]

export default function Home({ onStart }) {
  return (
    <section className="home">
      <div className="home-left">
        <div className="eyebrow">Free & subsidized legal help</div>
        <h1>Find out if you qualify for legal aid, and meet the right lawyer.</h1>
        <p className="muted lead">
          Enter your income and your legal problem. We check it against the government income
          threshold and match you with available lawyers who handle your type of case.
        </p>
        <button className="btn" onClick={onStart}>Check my eligibility →</button>
        <div className="stats">
          <div><strong>2 min</strong><span>to get a result</span></div>
          <div><strong>Civil & Criminal</strong><span>case types covered</span></div>
          <div><strong>5 cities</strong><span>20 registered lawyers</span></div>
        </div>
      </div>
      <div className="home-right">
        {steps.map(([title, text], i) => (
          <div key={i} className={`card step ${i === 2 ? 'highlight' : ''}`}>
            <div className="step-num">{i + 1}</div>
            <div><div className="step-title">{title}</div><div className="muted small">{text}</div></div>
          </div>
        ))}
      </div>
    </section>
  )
}
