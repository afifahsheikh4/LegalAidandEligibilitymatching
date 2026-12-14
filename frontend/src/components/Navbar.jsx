export default function Navbar({ page, setPage, admin, onLogout }) {
  const link = (id, label) => (
    <button className={`nav-link ${page === id ? 'active' : ''}`} onClick={() => setPage(id)}>{label}</button>
  )
  return (
    <nav className="navbar">
      <div className="logo" onClick={() => setPage('home')}>
        <div className="mark">⚖</div>LegalAid Match
        {admin && <span className="admin-tag">Admin</span>}
      </div>
      <div className="nav-links">
        {link('home', 'Home')}
        {link('apply', 'Check eligibility')}
        {link('admin', 'Admin')}
        {admin && <button className="nav-link" onClick={onLogout}>Log out</button>}
      </div>
    </nav>
  )
}
