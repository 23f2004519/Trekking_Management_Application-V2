<template>
  <div class="dashboard-layout" id="trekker-portal-layout">
    <!-- Sidebar -->
    <aside class="sidebar" id="trekker-sidebar">
      <!-- Sidebar Header -->
      <div class="sidebar-header">
        <div class="logo-container">
          <i class="bi bi-compass-fill text-white fs-4"></i>
        </div>
        <div>
          <h5 class="brand-title">TrekMate</h5>
          <span class="portal-badge">Trekker Portal</span>
        </div>
      </div>

      <!-- Navigation Links -->
      <nav class="sidebar-nav">
        <ul class="sidebar-menu">
          <li class="menu-item">
            <router-link to="/trekker/dashboard" class="sidebar-link">
              <i class="bi bi-grid-1x2-fill"></i>
              <span>Dashboard</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/trekker/browse" class="sidebar-link active">
              <i class="bi bi-search"></i>
              <span>Browse Treks</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/trekker/bookings" class="sidebar-link">
              <i class="bi bi-calendar-check-fill"></i>
              <span>My Bookings</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/trekker/profile" class="sidebar-link">
              <i class="bi bi-person-fill"></i>
              <span>My Profile</span>
            </router-link>
          </li>
        </ul>
      </nav>

      <!-- Logout Button -->
      <div class="sidebar-footer">
        <button class="logout-button" @click="handleLogout" id="btn-logout">
          <i class="bi bi-box-arrow-right"></i>
          <span>Logout</span>
        </button>
      </div>
    </aside>

    <!-- Main Content Area -->
    <main class="main-content" id="trekker-main-content">
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <h1 class="page-title">Browse Treks</h1>
          <p class="page-subtitle">Explore upcoming routes, find challenges, and secure your slot today.</p>
        </div>
        <div class="profile-pill">
          <div class="profile-avatar">
            T
          </div>
          <div class="profile-info">
            <div class="profile-name">Trekker</div>
            <div class="profile-role">Explorer Member</div>
          </div>
        </div>
      </header>

      <!-- Filter Controls Row -->
      <div class="row g-3 mb-5">
        <div class="col-md-5">
          <input
            type="text"
            class="form-control px-4 py-2.5 rounded-pill shadow-sm border-0 bg-white"
            v-model="searchQuery"
            placeholder="Search by route name or location..."
            @input="fetchTreks"
          />
        </div>
        <div class="col-md-3">
          <select class="form-select px-4 py-2.5 rounded-pill shadow-sm border-0 bg-white text-secondary fw-semibold" v-model="difficultyFilter" @change="fetchTreks">
            <option value="">All Difficulties</option>
            <option>Easy</option>
            <option>Moderate</option>
            <option>Hard</option>
          </select>
        </div>
      </div>

      <!-- Alerts Messaging -->
      <div v-if="successMessage" class="alert alert-success border-0 shadow-sm rounded-3 py-3 px-4 mb-4 d-flex align-items-center gap-2">
        <i class="bi bi-check-circle-fill"></i>
        <span>{{ successMessage }}</span>
      </div>
      <div v-if="errorMessage" class="alert alert-danger border-0 shadow-sm rounded-3 py-3 px-4 mb-4 d-flex align-items-center gap-2">
        <i class="bi bi-exclamation-triangle-fill"></i>
        <span>{{ errorMessage }}</span>
      </div>

      <!-- Treks Grid Content -->
      <div v-if="treks.length === 0" class="empty-state-card">
        <div class="empty-icon-wrapper">
          <i class="bi bi-map fs-1"></i>
        </div>
        <p class="empty-text">No treks are currently scheduled. Please check back later.</p>
      </div>

      <div v-else class="row g-4">
        <div class="col-md-6 col-lg-4" v-for="trek in treks" :key="trek.id">
          <div class="trek-grid-card">
            <div class="card-body-wrapper">
              <!-- Top Card Info -->
              <div>
                <h5 class="trek-title">{{ trek.name }}</h5>
                <p class="trek-location">
                  <i class="bi bi-geo-alt-fill text-muted me-1 small"></i>{{ trek.location }}
                </p>
                <div class="badge-row">
                  <span class="status-pill" :class="getDifficultyClass(trek.difficulty)">
                    {{ trek.difficulty }}
                  </span>
                  <span class="status-pill duration-badge">
                    {{ trek.duration_days }} Days
                  </span>
                </div>
                <p class="trek-description">{{ trek.description }}</p>
              </div>

              <!-- Bottom Card Info & Call To Action -->
              <div>
                <div class="trek-footer-pricing">
                  <div>
                    <span class="price-label">Price per seat</span>
                    <span class="price-value">Rs. {{ trek.price }}</span>
                  </div>
                  <div class="text-end">
                    <span class="slots-label">Available</span>
                    <span class="slots-value">{{ trek.available_slots }} slots</span>
                  </div>
                </div>

                <button
                  class="btn-booking-cta"
                  :class="trek.available_slots === 0 ? 'btn-sold-out' : 'btn-reserve'"
                  @click="openBookingModal(trek)"
                  :disabled="trek.available_slots === 0">
                  {{ trek.available_slots === 0 ? 'Sold Out' : 'Reserve Slot' }}
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Registration Booking Modal -->
      <div v-if="selectedTrek" class="modal-backdrop-custom" id="booking-modal">
        <div class="modal-dialog-custom">
          <!-- Modal Header -->
          <div class="modal-header-custom">
            <div>
              <span class="modal-pre-title">Booking Portal</span>
              <h5 class="modal-main-title">Confirm Your Registration</h5>
            </div>
            <button class="modal-close-btn" @click="selectedTrek = null">
              <i class="bi bi-x-lg"></i>
            </button>
          </div>
          
          <!-- Modal Body -->
          <div class="modal-body-custom">
            <div class="booking-summary-block">
              <h6 class="fw-bold text-dark mb-1">{{ selectedTrek.name }}</h6>
              <p class="text-muted small m-0 mb-2">{{ selectedTrek.location }}</p>
              <div class="d-flex justify-content-between text-secondary small mb-1">
                <span>Price per seat:</span>
                <span class="fw-bold text-dark">Rs. {{ selectedTrek.price }}</span>
              </div>
              <div class="d-flex justify-content-between text-secondary small">
                <span>Available Seats:</span>
                <span class="fw-bold text-dark">{{ selectedTrek.available_slots }} seats</span>
              </div>
            </div>

            <div class="mb-4">
              <label class="form-label-custom">Number of Attendees</label>
              <input
                type="number"
                class="form-control"
                v-model="numPeople"
                min="1"
                :max="selectedTrek.available_slots"
              />
            </div>

            <div class="d-flex justify-content-between align-items-center border-top pt-3">
              <span class="fw-bold text-dark">Total Bill:</span>
              <span class="fw-bold text-success fs-5">Rs. {{ selectedTrek.price * numPeople }}</span>
            </div>
          </div>
          
          <!-- Modal Footer -->
          <div class="modal-footer-custom gap-2">
            <button class="btn btn-outline-secondary px-4 py-2 rounded-pill fw-semibold" @click="selectedTrek = null">Cancel</button>
            <button class="btn-confirm-booking" @click="confirmBooking">Book Trek</button>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
// Imports
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

// Router
const router = useRouter()

// Reactive Variables
const treks = ref([])
const searchQuery = ref('')
const difficultyFilter = ref('')
const selectedTrek = ref(null)
const numPeople = ref(1)
const successMessage = ref('')
const errorMessage = ref('')

// Lifecycle Hooks
onMounted(async () => {
  await fetchTreks()
})

// API Functions
const fetchTreks = async () => {
  try {
    const params = {}
    if (searchQuery.value) params.search = searchQuery.value
    if (difficultyFilter.value) params.difficulty = difficultyFilter.value

    const response = await api.get('/trekker/treks', { params })
    treks.value = response.data.treks
  } catch (error) {
    console.error('Failed to fetch treks:', error)
  }
}

const getDifficultyClass = (difficulty) => {
  if (difficulty === 'Easy') return 'status-difficulty-easy'
  if (difficulty === 'Moderate') return 'status-difficulty-moderate'
  return 'status-difficulty-hard'
}

const openBookingModal = (trek) => {
  selectedTrek.value = trek
  numPeople.value = 1
  successMessage.value = ''
  errorMessage.value = ''
}

const confirmBooking = async () => {
  try {
    await api.post('/trekker/bookings', {
      trek_id: selectedTrek.value.id,
      num_people: numPeople.value,
    })
    successMessage.value = 'Trek booked successfully!'
    selectedTrek.value = null
    await fetchTreks()
  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Booking failed.'
    selectedTrek.value = null
  }
}

// Logout
const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>

<style scoped>
/* Main Layout */
.dashboard-layout {
  display: flex;
  min-height: 100vh;
  background-color: #f3f4f6;
}

/* Sidebar */
.sidebar {
  width: 280px;
  min-width: 280px;
  height: 100vh;
  position: sticky;
  top: 0;
  display: flex;
  flex-direction: column;
  z-index: 100;
  background-color: #198754;
  color: #ffffff;
}

.sidebar-header {
  padding: 1.5rem;
  display: flex;
  align-items: center;
  border-bottom: 1px solid rgba(255, 255, 255, 0.15);
}

.logo-container {
  background-color: rgba(255, 255, 255, 0.15);
  border-radius: 0.5rem;
  padding: 0.5rem;
  margin-right: 1rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.brand-title {
  font-weight: 700;
  margin: 0;
  color: #ffffff;
  letter-spacing: 0.05em;
}

.portal-badge {
  color: #a7f3d0;
  font-size: 0.75rem;
  text-transform: uppercase;
  font-family: monospace;
}

.sidebar-nav {
  flex-grow: 1;
  padding: 1.5rem 1rem;
}

.sidebar-menu {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  list-style: none;
  margin: 0;
  padding: 0;
}

.sidebar-link {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.75rem 1rem;
  border-radius: 0.5rem;
  text-decoration: none;
  color: rgba(255, 255, 255, 0.85);
  font-weight: 500;
  transition: all 0.2s ease-in-out;
}

.sidebar-link:hover {
  background-color: rgba(255, 255, 255, 0.1);
  color: #ffffff;
}

.sidebar-link.active {
  background-color: #ffffff;
  color: #198754 !important;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}

.sidebar-footer {
  padding: 1rem;
  border-top: 1px solid rgba(255, 255, 255, 0.15);
  margin-top: auto;
}

.logout-button {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  border-radius: 50rem;
  font-weight: 700;
  background-color: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #ffffff;
  transition: all 0.2s;
}

.logout-button:hover {
  background-color: #dc3545;
  border-color: #dc3545;
  color: #ffffff;
}

/* Header */
.main-content {
  flex-grow: 1;
  padding: 3rem;
  overflow-y: auto;
}

.page-header {
  margin-bottom: 3rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid #dee2e6;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.page-title {
  font-weight: 700;
  color: #198754;
  margin: 0;
}

.page-subtitle {
  color: #6c757d;
  margin: 0;
  margin-top: 0.25rem;
  font-size: 0.875rem;
}

.profile-pill {
  background-color: #ffffff;
  border: 1px solid #dee2e6;
  border-radius: 50rem;
  padding: 0.5rem 1.5rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.profile-pill:hover {
  transform: translateY(-1px);
}

.profile-avatar {
  background-color: #198754;
  color: #ffffff;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  width: 38px;
  height: 38px;
}

.profile-name {
  font-weight: 700;
  color: #212529;
  font-size: 0.95rem;
  line-height: 1.2;
}

.profile-role {
  color: #6c757d;
  font-size: 0.75rem;
}

/* Grid Cards */
.trek-grid-card {
  background-color: #ffffff;
  border: 0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border-radius: 1rem;
  overflow: hidden;
  height: 100%;
  transition: transform 0.2s, box-shadow 0.2s;
}

.trek-grid-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

.card-body-wrapper {
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 100%;
}

.trek-title {
  font-weight: 700;
  color: #212529;
  margin-bottom: 0.5rem;
}

.trek-location {
  color: #6c757d;
  margin-bottom: 1rem;
  font-size: 0.875rem;
}

.badge-row {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 1rem;
  flex-wrap: wrap;
}

.trek-description {
  color: #495057;
  font-size: 0.875rem;
  line-height: 1.5;
  margin-bottom: 1.5rem;
  display: -webkit-box;
  
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.trek-footer-pricing {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 1rem;
  margin-bottom: 1rem;
  border-top: 1px solid #f3f4f6;
}

.price-label, .slots-label {
  display: block;
  font-size: 0.75rem;
  color: #6c757d;
}

.price-value {
  font-weight: 700;
  color: #198754;
  font-size: 1.25rem;
}

.slots-value {
  font-weight: 600;
  color: #212529;
}

.btn-booking-cta {
  width: 100%;
  padding: 0.625rem;
  border-radius: 50rem;
  font-weight: 700;
  border: 1px solid transparent;
  transition: all 0.2s;
}

.btn-reserve {
  background-color: #198754;
  color: #ffffff;
}

.btn-reserve:hover {
  background-color: #157347;
}

.btn-sold-out {
  background-color: #e5e7eb;
  color: #9ca3af;
  cursor: not-allowed;
}

/* Badges & Pills */
.status-pill {
  padding: 0.4rem 0.8rem;
  font-weight: 600;
  font-size: 0.75rem;
  border-radius: 50rem;
}

.status-difficulty-easy {
  background-color: #e8f5e9;
  color: #1b5e20;
}

.status-difficulty-moderate {
  background-color: #fff3e0;
  color: #e65100;
}

.status-difficulty-hard {
  background-color: #ffe4e6;
  color: #b91c1c;
}

.duration-badge {
  background-color: #f3f4f6;
  color: #212529;
  border: 1px solid #e5e7eb;
}

/* Empty States */
.empty-state-card {
  padding: 4rem 2rem;
  text-align: center;
  background-color: #ffffff;
  border-radius: 1rem;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

.empty-icon-wrapper {
  color: #6c757d;
  margin-bottom: 1.5rem;
}

.empty-text {
  color: #6c757d;
  margin: 0;
}

/* Modals */
.modal-backdrop-custom {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background-color: rgba(0, 0, 0, 0.4);
  backdrop-filter: blur(4px);
  z-index: 1050;
  padding: 1rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-dialog-custom {
  width: 100%;
  max-width: 500px;
  background-color: #ffffff;
  border-radius: 1rem;
  box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  border: 1px solid #dee2e6;
  animation: modal-fade-in 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

.modal-header-custom {
  padding: 1.5rem;
  border-bottom: 1px solid #dee2e6;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: #f8f9fa;
}

.modal-pre-title {
  background-color: #e8f5e9;
  color: #198754;
  margin-bottom: 0.25rem;
  padding: 0.25rem 0.5rem;
  border-radius: 50rem;
  text-transform: uppercase;
  font-size: 0.75rem;
  font-family: monospace;
  font-weight: 600;
  display: inline-block;
}

.modal-main-title {
  font-weight: 700;
  color: #212529;
  margin: 0;
}

.modal-close-btn {
  border: 0;
  background: transparent;
  color: #6c757d;
  font-size: 1.5rem;
  transition: all 0.2s;
}

.modal-close-btn:hover {
  transform: rotate(90deg);
  color: #dc3545;
}

.modal-body-custom {
  padding: 1.5rem;
}

.booking-summary-block {
  background-color: #f8f9fa;
  border-radius: 0.5rem;
  padding: 1rem;
  margin-bottom: 1.5rem;
  border: 1px solid #dee2e6;
}

.form-label-custom {
  font-weight: 700;
  color: #495057;
  font-size: 0.75rem;
  text-transform: uppercase;
  margin-bottom: 0.5rem;
  display: block;
}

.modal-footer-custom {
  padding: 1rem 1.5rem;
  background-color: #f8f9fa;
  border-top: 1px solid #dee2e6;
  display: flex;
  justify-content: end;
}

.btn-confirm-booking {
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  padding: 0.5rem 1.5rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
}

.btn-confirm-booking:hover {
  background-color: #157347;
}

@keyframes modal-fade-in {
  from {
    opacity: 0;
    transform: translateY(20px) scale(0.98);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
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
</style>
