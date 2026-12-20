// All calls to the Flask backend live here.
async function request(path, options = {}) {
  const res = await fetch(`/api${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
  })
  const data = await res.json().catch(() => ({}))
  if (!res.ok) throw new Error(data.error || 'Server error. Is the Flask backend running?')
  return data
}

export const getRule = () => request('/rule')
export const getCities = () => request('/cities')
export const checkEligibility = (form) =>
  request('/check', { method: 'POST', body: JSON.stringify(form) })
export const sendReferral = (applicant, lawyerId) =>
  request('/referral', { method: 'POST', body: JSON.stringify({ applicant, lawyerId }) })
export const adminLogin = (pin) =>
  request('/admin/login', { method: 'POST', body: JSON.stringify({ pin }) })
export const adminLawyers = (pin) =>
  request('/admin/lawyers', { headers: { 'X-Admin-Pin': pin } })
export const updateThreshold = (pin, threshold) =>
  request('/admin/threshold', {
    method: 'PUT', headers: { 'X-Admin-Pin': pin }, body: JSON.stringify({ threshold }),
  })
export const setAvailability = (pin, lawyerId, available) =>
  request(`/admin/lawyers/${lawyerId}/availability`, {
    method: 'PUT', headers: { 'X-Admin-Pin': pin }, body: JSON.stringify({ available }),
  })

export const rs = (n) => `Rs ${Number(n).toLocaleString('en-PK')}`
