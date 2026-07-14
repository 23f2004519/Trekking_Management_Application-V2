<template>
  <div class="d-flex min-vh-100 bg-light-grey" id="trekker-portal-layout">
    <!-- Sidebar -->
    <aside class="sidebar bg-success text-white d-flex flex-column" id="trekker-sidebar">
      <!-- App Logo / Name -->
      <div class="sidebar-brand px-4 py-4 d-flex align-items-center border-bottom border-success-subtle">
        <div class="logo-box bg-white-trans rounded-3 p-2 me-3 d-flex align-items-center justify-content-center">
          <i class="bi bi-compass-fill text-white fs-4"></i>
        </div>
        <div>
          <h5 class="fw-bold m-0 text-white tracking-wide">TrekMate</h5>
          <span class="text-success-light small tracking-wider uppercase font-monospace">Trekker Portal</span>
        </div>
      </div>

      <!-- Navigation Links -->
      <nav class="sidebar-nav flex-grow-1 px-3 py-4">
        <ul class="nav flex-column gap-2 list-unstyled m-0">
          <li class="nav-item">
            <router-link to="/trekker/dashboard" class="nav-link d-flex align-items-center gap-3 px-3 py-2.5 rounded">
              <i class="bi bi-grid-1x2-fill"></i>
              <span>Dashboard</span>
            </router-link>
          </li>
          <li class="nav-item">
            <router-link to="/trekker/browse" class="nav-link d-flex align-items-center gap-3 px-3 py-2.5 rounded">
              <i class="bi bi-search"></i>
              <span>Browse Treks</span>
            </router-link>
          </li>
          <li class="nav-item">
            <router-link to="/trekker/bookings" class="nav-link d-flex align-items-center gap-3 px-3 py-2.5 rounded active">
              <i class="bi bi-calendar-check-fill"></i>
              <span>My Bookings</span>
            </router-link>
          </li>
          <li class="nav-item">
            <router-link to="/trekker/profile" class="nav-link d-flex align-items-center gap-3 px-3 py-2.5 rounded">
              <i class="bi bi-person-fill"></i>
              <span>My Profile</span>
            </router-link>
          </li>
        </ul>
      </nav>

      <!-- Logout Button at bottom -->
      <div class="p-3 border-top border-success-subtle mt-auto">
        <button class="btn btn-logout-danger w-100 d-flex align-items-center justify-content-center gap-2 py-2 rounded-pill fw-bold shadow-sm" @click="handleLogout" id="btn-logout">
          <i class="bi bi-box-arrow-right"></i>
          <span>Logout</span>
        </button>
      </div>
    </aside>

    <!-- Main Content Area -->
    <main class="flex-grow-1 p-4 p-md-5 overflow-auto" id="trekker-main-content">
      <!-- Header -->
      <header class="mb-5 pb-3 border-bottom d-flex justify-content-between align-items-center">
        <div>
          <h1 class="fw-bold text-success m-0">My Bookings</h1>
          <p class="text-muted m-0 small mt-1">Review your trekking itinerary, download statements, or manage reservations.</p>
        </div>
        <div class="profile-card bg-white shadow-sm border rounded-pill px-4 py-2 d-flex align-items-center gap-3">
          <div class="avatar bg-success text-white rounded-circle d-flex align-items-center justify-content-center fw-bold" style="width: 38px; height: 38px;">
            T
          </div>
          <div class="text-start">
            <div class="fw-bold text-dark lh-sm" style="font-size: 0.95rem;">Trekker</div>
            <div class="text-muted small" style="font-size: 0.75rem;">Explorer Member</div>
          </div>
        </div>
      </header>

      <!-- Export Panel -->
      <div class="d-flex justify-content-between align-items-center mb-4">
        <h4 class="fw-bold text-dark m-0">Trekking History</h4>
        <div class="d-flex gap-2">
          <button :disabled="isExporting" class="btn btn-success px-4 py-2 rounded-pill fw-bold shadow-sm d-flex align-items-center gap-2" @click="exportCSV">
            <i class="bi bi-arrow-repeat" :class="{ 'spin': isExporting }" v-if="isExporting"></i>
            <i class="bi bi-download" v-else></i>
            <span>{{ isExporting ? 'Exporting...' : 'Export as CSV' }}</span>
          </button>
          <button v-if="downloadReady" class="btn btn-outline-success px-4 py-2 rounded-pill fw-bold shadow-sm d-flex align-items-center gap-2" @click="downloadCSVFile">
            <i class="bi bi-file-earmark-arrow-down"></i>
            <span>Download CSV</span>
          </button>
        </div>
      </div>

      <!-- Alerts -->
      <div v-if="successMessage" class="alert alert-success border-0 shadow-sm rounded-3 py-3 px-4 mb-4 d-flex align-items-center gap-2">
        <i class="bi bi-check-circle-fill"></i>
        <span>{{ successMessage }}</span>
      </div>
      <div v-if="errorMessage" class="alert alert-danger border-0 shadow-sm rounded-3 py-3 px-4 mb-4 d-flex align-items-center gap-2">
        <i class="bi bi-exclamation-triangle-fill"></i>
        <span>{{ errorMessage }}</span>
      </div>

      <!-- Booking History Card -->
      <div class="card border-0 shadow-sm rounded-4 bg-white" id="bookings-table-container">
        <div class="card-header bg-white border-0 py-4 px-4">
          <h5 class="fw-bold text-dark m-0">Your Expeditions</h5>
        </div>
        <div class="card-body p-0">
          <div v-if="bookings.length === 0" class="p-5 text-center">
            <div class="mb-3 text-muted">
              <i class="bi bi-calendar-x fs-1"></i>
            </div>
            <p class="text-muted mb-3">No bookings made yet.</p>
            <router-link to="/trekker/browse" class="btn btn-success px-4 py-2 rounded-pill fw-bold shadow-sm">
              Browse & Book a Trek
            </router-link>
          </div>
          <div v-else class="table-responsive px-2 pb-3">
            <table class="table table-hover align-middle mb-0" id="bookings-table">
              <thead>
                <tr>
                  <th class="px-4 text-muted small text-uppercase py-3">Trek</th>
                  <th class="text-muted small text-uppercase py-3">Location</th>
                  <th class="text-muted small text-uppercase py-3">People</th>
                  <th class="text-muted small text-uppercase py-3">Amount</th>
                  <th class="text-muted small text-uppercase py-3">Booking Date</th>
                  <th class="text-muted small text-uppercase py-3">Status</th>
                  <th class="text-muted small text-uppercase py-3 text-end px-4">Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="booking in bookings" :key="booking.id" class="border-bottom-0">
                  <td class="px-4 py-3.5 fw-bold text-dark">{{ booking.trek_name }}</td>
                  <td class="py-3.5 text-secondary">{{ booking.trek_location }}</td>
                  <td class="py-3.5 text-secondary fw-semibold">{{ booking.num_people }}</td>
                  <td class="py-3.5 text-success fw-bold">Rs. {{ booking.total_amount }}</td>
                  <td class="py-3.5 text-secondary">{{ new Date(booking.booking_date).toLocaleDateString() }}</td>
                  <td class="py-3.5">
                    <span class="badge badge-pill shadow-xs"
                      :class="{
                        'status-booked': booking.booking_status === 'booked',
                        'status-cancelled': booking.booking_status === 'cancelled',
                        'status-completed': booking.booking_status === 'completed',
                      }">
                      {{ booking.booking_status }}
                    </span>
                  </td>
                  <td class="py-3.5 text-end px-4">
                    <button
                      v-if="booking.booking_status === 'booked'"
                      class="btn btn-sm btn-outline-danger px-3 rounded-pill fw-bold"
                      @click="cancelBooking(booking.id)">
                      Cancel
                    </button>
                    <span v-else class="text-muted small fw-semibold">-</span>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </main>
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
const isExporting = ref(false)
const downloadReady = ref(false)

onMounted(async () => {
  await fetchBookings()
  await checkExportStatus()
})

const fetchBookings = async () => {
  try {
    const response = await api.get('/trekker/bookings')
    bookings.value = response.data.bookings
  } catch (error) {
    console.error('Failed to fetch bookings:', error)
  }
}

const checkExportStatus = async () => {
  try {
    const response = await api.get('/trekker/export-status')
    if (response.data.status === 'ready') {
      downloadReady.value = true
    }
  } catch (error) {
    console.error('Failed to check export status:', error)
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
  successMessage.value = ''
  errorMessage.value = ''
  isExporting.value = true
  downloadReady.value = false
  try {
    await api.post('/trekker/export-csv')
    successMessage.value = 'CSV export started! Generating and sending email fallback...'
    
    let attempts = 0
    const interval = setInterval(async () => {
      attempts++
      try {
        const response = await api.get('/trekker/export-status')
        if (response.data.status === 'ready') {
          clearInterval(interval)
          isExporting.value = false
          downloadReady.value = true
          successMessage.value = 'CSV Export is ready! You can now download it directly or receive it via email.'
        }
      } catch (err) {
        console.error('Error checking export status:', err)
      }
      
      if (attempts >= 30) {
        clearInterval(interval)
        isExporting.value = false
        errorMessage.value = 'Export took longer than expected. Please check your email or try again.'
      }
    }, 2000)
  } catch (error) {
    isExporting.value = false
    errorMessage.value = 'Failed to start export. Please try again.'
  }
}

const downloadCSVFile = async () => {
  try {
    const response = await api.get('/trekker/download-csv', { responseType: 'blob' })
    const url = window.URL.createObjectURL(new Blob([response.data]))
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', 'booking_history.csv')
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    successMessage.value = 'CSV downloaded successfully!'
  } catch (error) {
    errorMessage.value = 'Failed to download CSV file. Please try exporting again.'
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>

<style scoped>
/* Page Layout */
.bg-light-grey {
  background-color: #f3f4f6;
}

/* Sidebar Styling */
.sidebar {
  width: 280px;
  min-width: 280px;
  height: 100vh;
  position: sticky;
  top: 0;
  display: flex;
  flex-direction: column;
  z-index: 100;
}

.bg-white-trans {
  background-color: rgba(255, 255, 255, 0.15);
}

.text-success-light {
  color: #a7f3d0;
  font-size: 0.75rem;
}

.sidebar-nav .nav-link {
  color: rgba(255, 255, 255, 0.85);
  font-weight: 500;
  transition: all 0.2s ease-in-out;
}

.sidebar-nav .nav-link:hover {
  background-color: rgba(255, 255, 255, 0.1);
  color: #ffffff;
}

.sidebar-nav .nav-link.active {
  background-color: #ffffff;
  color: #198754 !important;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}

.btn-logout-danger {
  background-color: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #ffffff;
  transition: all 0.2s;
}

.btn-logout-danger:hover {
  background-color: #dc3545;
  border-color: #dc3545;
  color: #ffffff;
}

/* Header Profile Pill */
.profile-card {
  transition: all 0.2s;
}
.profile-card:hover {
  transform: translateY(-1px);
}

/* Tables and Badges */
.table-hover tbody tr {
  transition: background-color 0.15s ease-in-out;
}

.badge-pill {
  padding: 0.5em 1em;
  font-weight: 600;
  font-size: 0.75rem;
  border-radius: 50rem;
}

.status-booked {
  background-color: #e8f5e9;
  color: #198754;
}

.status-cancelled {
  background-color: #ffe4e6;
  color: #dc3545;
}

.status-completed {
  background-color: #f3f4f6;
  color: #1f2937;
}

/* Scrollbars */
::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}
::-webkit-scrollbar-track {
  background: transparent;
}
::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

.spin {
  animation: spin-animation 1s infinite linear;
  display: inline-block;
}
@keyframes spin-animation {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}
</style>