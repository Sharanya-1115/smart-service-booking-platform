import { useEffect, useState } from 'react'
import api from '../api'

export default function HomePage() {
  const [services, setServices] = useState([])
  const [search, setSearch] = useState('')

  const loadServices = async () => {
    const res = await api.get(`services/${search ? `?search=${encodeURIComponent(search)}` : ''}`)
    setServices(res.data)
  }

  useEffect(() => {
    loadServices()
  }, [])

  return (
    <div className="container">
      <section className="hero">
        <h1>Find trusted local professionals</h1>
        <p>Book plumbers, electricians, tutors, pet care experts, and more with real-time status tracking.</p>
        <div className="search-row">
          <input value={search} onChange={(e) => setSearch(e.target.value)} placeholder="Search by service, city, or category" />
          <button onClick={loadServices}>Search</button>
        </div>
      </section>

      <section>
        <h2>Available Services</h2>
        <div className="grid">
          {services.map((service) => (
            <div key={service.id} className="card">
              <h3>{service.title}</h3>
              <p>{service.description}</p>
              <p><strong>Category:</strong> {service.category_detail?.name}</p>
              <p><strong>City:</strong> {service.city}</p>
              <p><strong>Price:</strong> ₹{service.price}</p>
              <p><strong>Provider:</strong> {service.provider?.username}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  )
}
