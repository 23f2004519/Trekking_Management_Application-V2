<template>
  <div class="container-fluid">

    <nav class="navbar navbar-dark bg-dark px-4">
      <span class="navbar-brand">TrekMate Admin</span>
      <div>
        <router-link to="/admin/dashboard" class="btn btn-outline-light btn-sm me-2">Dashboard</router-link>
        <router-link to="/admin/treks" class="btn btn-outline-light btn-sm me-2">Treks</router-link>
        <router-link to="/admin/staff" class="btn btn-outline-light btn-sm me-2">Staff</router-link>
        <router-link to="/admin/users" class="btn btn-outline-light btn-sm me-2">Users</router-link>
        <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container mt-4">

      <h4 class="mb-4">All Bookings</h4>

      <!-- Search -->
      <div class="mb-3">
        <input
          type="text"
          class="form-control"
          v-model="searchQuery"
          placeholder="Search by user name or trek name..."
        />
      </div>

      <div class="card">
        <div class="card-header">Booking Records</div>
        <div class="card-body">
          <div v-if="filteredBookings.length === 0">
            <p class="text-muted">No bookings found.</p>
          </div>
          <table v-else class="table table-striped">
            <thead>
              <tr>
                <th>ID</th>
                <th>User</th>
                <th>Trek</th>
                <th>People</th>
                <th>Amount</th>
                <th>Booking Date</th>
                <th>Status</th>
                <th>Payment</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="booking in filteredBookings" :key="booking.id">
                <td>{{ booking.id }}</td>
                <td>{{ booking.user_name }}</td>
                <td>{{ booking.trek_name }}</td>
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
                  <span class="badge"
                    :class="booking.payment_status === 'paid' ? 'bg-success' : 'bg-warning'">
                    {{ booking.payment_status }}
                  </span>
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
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

const router = useRouter()
const bookings = ref([])
const searchQuery = ref('')

const filteredBookings = computed(() => {
  if (!searchQuery.value) return bookings.value
  const query = searchQuery.value.toLowerCase()
  return bookings.value.filter(
    (b) =>
      b.user_name?.toLowerCase().includes(query) ||
      b.trek_name?.toLowerCase().includes(query)
  )
})

onMounted(async () => {
  try {
    const response = await api.get('/admin/bookings')
    bookings.value = response.data.bookings
  } catch (error) {
    console.error('Failed to fetch bookings:', error)
  }
})

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>