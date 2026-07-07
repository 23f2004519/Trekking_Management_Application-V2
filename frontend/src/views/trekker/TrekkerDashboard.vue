<template>
  <div class="container-fluid">

    <nav class="navbar navbar-dark bg-success px-4">
      <span class="navbar-brand">TrekMate</span>
      <div>
        <span class="text-light me-3">Welcome, {{ userName }}</span>
        <router-link to="/trekker/browse" class="btn btn-outline-light btn-sm me-2">
          Browse Treks
        </router-link>
        <router-link to="/trekker/bookings" class="btn btn-outline-light btn-sm me-2">
          My Bookings
        </router-link>
        <router-link to="/trekker/profile" class="btn btn-outline-light btn-sm me-2">
          My Profile
        </router-link>
        <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container mt-4">

      <h4 class="mb-4">My Dashboard</h4>

      <!-- Stats Cards -->
      <div class="row mb-4">
        <div class="col-md-4">
          <div class="card text-white bg-primary">
            <div class="card-body">
              <h6 class="card-title">Total Bookings</h6>
              <h2>{{ totalBookings }}</h2>
            </div>
          </div>
        </div>
        <div class="col-md-4">
          <div class="card text-white bg-success">
            <div class="card-body">
              <h6 class="card-title">Active Bookings</h6>
              <h2>{{ activeBookings }}</h2>
            </div>
          </div>
        </div>
        <div class="col-md-4">
          <div class="card text-white bg-secondary">
            <div class="card-body">
              <h6 class="card-title">Completed Treks</h6>
              <h2>{{ completedBookings }}</h2>
            </div>
          </div>
        </div>
      </div>

      <!-- Recent Bookings -->
      <div class="card">
        <div class="card-header">My Recent Bookings</div>
        <div class="card-body">
          <div v-if="bookings.length === 0">
            <p class="text-muted">No bookings yet. <router-link to="/trekker/browse">Browse treks</router-link> to get started!</p>
          </div>
          <table v-else class="table table-striped">
            <thead>
              <tr>
                <th>Trek</th>
                <th>Location</th>
                <th>People</th>
                <th>Amount</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="booking in bookings.slice(0, 5)" :key="booking.id">
                <td>{{ booking.trek_name }}</td>
                <td>{{ booking.trek_location }}</td>
                <td>{{ booking.num_people }}</td>
                <td>Rs. {{ booking.total_amount }}</td>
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

// localStorage se user ka naam nikalna
const userName = ref(JSON.parse(localStorage.getItem('user') || '{}').name || 'Trekker')

// computed properties — bookings list se automatically calculate hongi
const totalBookings = computed(() => bookings.value.length)

const activeBookings = computed(() =>
  bookings.value.filter((b) => b.booking_status === 'booked').length
)

const completedBookings = computed(() =>
  bookings.value.filter((b) => b.booking_status === 'completed').length
)

onMounted(async () => {
  try {
    const response = await api.get('/trekker/bookings')
    bookings.value = response.data.bookings
  } catch (error) {
    console.error('Failed to load dashboard:', error)
  }
})

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>