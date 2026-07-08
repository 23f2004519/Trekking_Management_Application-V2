<template>
  <div class="container-fluid">

    <nav class="navbar navbar-dark bg-success px-4">
      <span class="navbar-brand">TrekMate</span>
      <div>
        <router-link to="/trekker/dashboard" class="btn btn-outline-light btn-sm me-2">Dashboard</router-link>
        <router-link to="/trekker/browse" class="btn btn-outline-light btn-sm me-2">Browse Treks</router-link>
        <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container mt-4">

      <!-- Export button header ke saath -->
      <div class="d-flex justify-content-between align-items-center mb-4">
        <h4>My Bookings</h4>
        <button class="btn btn-success" @click="exportCSV">
          Export as CSV
        </button>
      </div>

      <div v-if="successMessage" class="alert alert-success">{{ successMessage }}</div>
      <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>

      <div class="card">
        <div class="card-header">Trekking History</div>
        <div class="card-body">
          <div v-if="bookings.length === 0">
            <p class="text-muted">
              No bookings yet.
              <router-link to="/trekker/browse">Browse treks</router-link> to book one!
            </p>
          </div>
          <table v-else class="table table-striped">
            <thead>
              <tr>
                <th>Trek</th>
                <th>Location</th>
                <th>People</th>
                <th>Amount</th>
                <th>Booking Date</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="booking in bookings" :key="booking.id">
                <td>{{ booking.trek_name }}</td>
                <td>{{ booking.trek_location }}</td>
                <td>{{ booking.num_people }}</td>
                <td>Rs. {{ booking.total_amount }}</td>
                <td>{{ new Date(booking.booking_date).toLocaleDateString() }}</td>
                <td>
                  <span class="badge"
                    :class="{
                      'bg-success': booking.booking_status === 'booked',
                      'bg-danger': booking.booking_status === 'cancelled',
                      'bg-dark': booking.booking_status === 'completed',
                    }">
                    {{ booking.booking_status }}
                  </span>
                </td>
                <td>
                  <button
                    v-if="booking.booking_status === 'booked'"
                    class="btn btn-danger btn-sm"
                    @click="cancelBooking(booking.id)">
                    Cancel
                  </button>
                  <span v-else class="text-muted">-</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

const router = useRouter()
const bookings = ref([])
const successMessage = ref('')
const errorMessage = ref('')

onMounted(async () => {
  await fetchBookings()
})

const fetchBookings = async () => {
  try {
    const response = await api.get('/trekker/bookings')
    bookings.value = response.data.bookings
  } catch (error) {
    console.error('Failed to fetch bookings:', error)
  }
}

const cancelBooking = async (bookingId) => {
  if (!confirm('Are you sure you want to cancel this booking?')) return
  try {
    await api.put(`/trekker/bookings/${bookingId}/cancel`)
    successMessage.value = 'Booking cancelled successfully.'
    await fetchBookings()
  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Failed to cancel booking.'
  }
}

const exportCSV = async () => {
  try {
    await api.post('/trekker/export-csv')
    successMessage.value = 'CSV export started! You will receive an email shortly.'
  } catch (error) {
    errorMessage.value = 'Failed to start export. Please try again.'
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>