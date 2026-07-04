<template>
  <div class="container-fluid">

    <!-- Navbar -->
    <nav class="navbar navbar-dark bg-dark px-4">
      <span class="navbar-brand">TrekMate Admin</span>
      <router-link to="/admin/treks" class="btn btn-outline-light btn-sm me-2">
        Manage Treks
      </router-link>
      <router-link to="/admin/staff" class="btn btn-outline-light btn-sm me-2">
        Manage Staff
      </router-link>
      <router-link to="/admin/users" class="btn btn-outline-light btn-sm me-2">
        Manage Users
      </router-link>
      <router-link to="/admin/bookings" class="btn btn-outline-light btn-sm me-2">
        Bookings
      </router-link>
      <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
    </nav>

    <div class="container mt-4">

      <h4 class="mb-4">Dashboard</h4>

      <!-- Stats Cards -->
      <div class="row mb-4">
        <div class="col-md-3">
          <div class="card text-white bg-primary">
            <div class="card-body">
              <h6 class="card-title">Total Treks</h6>
              <h2>{{ stats.total_treks }}</h2>
            </div>
          </div>
        </div>
        <div class="col-md-3">
          <div class="card text-white bg-success">
            <div class="card-body">
              <h6 class="card-title">Total Users</h6>
              <h2>{{ stats.total_users }}</h2>
            </div>
          </div>
        </div>
        <div class="col-md-3">
          <div class="card text-white bg-warning">
            <div class="card-body">
              <h6 class="card-title">Total Staff</h6>
              <h2>{{ stats.total_staff }}</h2>
            </div>
          </div>
        </div>
        <div class="col-md-3">
          <div class="card text-white bg-danger">
            <div class="card-body">
              <h6 class="card-title">Total Bookings</h6>
              <h2>{{ stats.total_bookings }}</h2>
            </div>
          </div>
        </div>
      </div>

      <!-- Recent Bookings -->
      <div class="card">
        <div class="card-header">Recent Bookings</div>
        <div class="card-body">
          <div v-if="stats.recent_bookings && stats.recent_bookings.length === 0">
            <p class="text-muted">No bookings yet.</p>
          </div>
          <table v-else class="table table-striped">
            <thead>
              <tr>
                <th>Booking ID</th>
                <th>User</th>
                <th>Trek</th>
                <th>Date</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="booking in stats.recent_bookings" :key="booking.id">
                <td>{{ booking.id }}</td>
                <td>{{ booking.user_name }}</td>
                <td>{{ booking.trek_name }}</td>
                <td>{{ new Date(booking.booking_date).toLocaleDateString() }}</td>
                <td>
                  <span class="badge bg-success">{{ booking.booking_status }}</span>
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

// Dashboard stats yahan store hongi
const stats = ref({
  total_treks: 0,
  total_users: 0,
  total_staff: 0,
  total_bookings: 0,
  recent_bookings: [],
})

// Component load hone par dashboard data fetch kare
onMounted(async () => {
  try {
    const response = await api.get('/admin/dashboard')
    stats.value = response.data
  } catch (error) {
    console.error('Failed to load dashboard:', error)
  }
})

const handleLogout = () => {
  // LocalStorage saaf karo aur login pe bhejo
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>