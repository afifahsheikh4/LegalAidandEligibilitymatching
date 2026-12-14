export default function Footer({ tag }) {
  return (
    <footer className="footer">
      <span>SE201 Project · Team Sleepers · Zara Amin & Afifah Sheikh</span>
      <span>{tag || 'Prototype'}</span>
    </footer>
  )
}
