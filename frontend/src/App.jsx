import { useState } from 'react'
import Navbar from './components/Navbar.jsx'
import Footer from './components/Footer.jsx'
import Home from './components/Home.jsx'
import ApplyForm from './components/ApplyForm.jsx'
import Results from './components/Results.jsx'
import Admin from './components/Admin.jsx'

export default function App() {
  // which screen is showing: home | apply | results | admin
  const [page, setPage] = useState('home')
  const [form, setForm] = useState({ name: '', income: '', category: 'civil', city: '', description: '' })
  const [result, setResult] = useState(null)
  const [adminPin, setAdminPin] = useState(null)

  const footerTags = {
    home: '', apply: 'FR-02 – FR-05',
    results: result && !result.eligible ? 'FR-21 · FR-22'
      : result && result.lawyers.length === 0 ? 'FR-19 – FR-21 · FR-28' : 'FR-19 – FR-21 · FR-24 – FR-27',
    admin: 'FR-23 · FR-29 · FR-32 · NFR-06',
  }

  return (
    <div className="app">
      <Navbar page={page} setPage={setPage} admin={page === 'admin' && adminPin}
              onLogout={() => { setAdminPin(null); setPage('home') }} />
      <main>
        {page === 'home' && <Home onStart={() => setPage('apply')} />}
        {page === 'apply' && (
          <ApplyForm form={form} setForm={setForm}
                     onResult={(r) => { setResult(r); setPage('results') }} />
        )}
        {page === 'results' && result && (
          <Results result={result} applicant={form.name}
                   onEdit={() => setPage('apply')} onHome={() => setPage('home')} />
        )}
        {page === 'admin' && <Admin pin={adminPin} setPin={setAdminPin} />}
      </main>
      <Footer tag={footerTags[page]} />
    </div>
  )
}
