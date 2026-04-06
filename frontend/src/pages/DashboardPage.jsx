import { useEffect, useState } from 'react'
import api from '../api'

export default function DashboardPage() {
  const [summary, setSummary] = useState(null)
  const [bookings, setBookings] = useState([])
  const [error, setError] = useState('')

  useEffect(() => {
    const load = async () => {
      try {
        const [summaryRes, bookingsRes] = await Promise.all([
          api.get('dashboard/summary/'),
          api.get('bookings/')
        ])
        setSummary(summaryRes.data)
        setBookings(bookingsRes.data)
      } catch {
        setError('Login required to view dashboard')
      }
    }
    load()
  }, [])

  if (error) return <div className="container"><p className="error">{error}</p></div>
  if (!summary) return <div className="container"><p>Loading...</p></div>

  return (
    <div className="container">
      <h1>Dashboard</h1>
      <div className="grid stats-grid">
        <div className="card"><h3>Role</h3><p>{summary.role}</p></div>
        <div className="card"><h3>Total Bookings</h3><p>{summary.total_bookings}</p></div>
        <div className="card"><h3>Pending</h3><p>{summary.pending_bookings}</p></div>
        <div className="card"><h3>Completed</h3><p>{summary.completed_bookings}</p></div>
        <div className="card"><h3>Avg Rating</h3><p>{summary.average_rating}</p></div>
        {summary.role === 'provider' && <div className="card"><h3>Total Services</h3><p>{summary.total_services}</p></div>}
      </div>

      <h2>Recent Bookings</h2>
      <div className="grid">
        {bookings.map((booking) => (
          <div key={booking.id} className="card">
            <h3>{booking.service_detail?.title}</h3>
            <p><strong>Date:</strong> {booking.booking_date} {booking.booking_time}</p>
            <p><strong>Status:</strong> {booking.status}</p>
            <p><strong>Address:</strong> {booking.address}</p>
            <p><strong>Notes:</strong> {booking.notes || '—'}</p>
          </div>
        ))}
      </div>
    </div>
  )
}
