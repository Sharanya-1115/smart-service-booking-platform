import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../api'

export default function RegisterPage() {
  const navigate = useNavigate()
  const [form, setForm] = useState({
    username: '', email: '', password: '', role: 'user', phone: '', city: '', business_name: ''
  })

  const submit = async (e) => {
    e.preventDefault()
    const payload = {
      username: form.username,
      email: form.email,
      password: form.password,
      role: form.role,
      phone: form.phone,
      city: form.city,
    }
    if (form.role === 'provider') {
      payload.provider_profile = {
        business_name: form.business_name,
        bio: 'New provider on the platform',
        experience_years: 1,
        available_now: true,
      }
    }
    await api.post('auth/register/', payload)
    navigate('/login')
  }

  return (
    <div className="container small">
      <form className="card form" onSubmit={submit}>
        <h2>Create Account</h2>
        <input placeholder="Username" value={form.username} onChange={(e) => setForm({ ...form, username: e.target.value })} />
        <input placeholder="Email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} />
        <input type="password" placeholder="Password" value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} />
        <select value={form.role} onChange={(e) => setForm({ ...form, role: e.target.value })}>
          <option value="user">User</option>
          <option value="provider">Provider</option>
        </select>
        <input placeholder="Phone" value={form.phone} onChange={(e) => setForm({ ...form, phone: e.target.value })} />
        <input placeholder="City" value={form.city} onChange={(e) => setForm({ ...form, city: e.target.value })} />
        {form.role === 'provider' && (
          <input placeholder="Business Name" value={form.business_name} onChange={(e) => setForm({ ...form, business_name: e.target.value })} />
        )}
        <button type="submit">Register</button>
      </form>
    </div>
  )
}
