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
            <router-link to="/trekker/bookings" class="nav-link d-flex align-items-center gap-3 px-3 py-2.5 rounded">
              <i class="bi bi-calendar-check-fill"></i>
              <span>My Bookings</span>
            </router-link>
          </li>
          <li class="nav-item">
            <router-link to="/trekker/profile" class="nav-link d-flex align-items-center gap-3 px-3 py-2.5 rounded active">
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
          <h1 class="fw-bold text-success m-0">My Profile</h1>
          <p class="text-muted m-0 small mt-1">Manage your account information, phone number, and preferences.</p>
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

      <!-- Profile Card Container -->
      <div class="row">
        <div class="col-xl-8 col-lg-8">
          <div class="card border-0 shadow-sm rounded-4 bg-white overflow-hidden" id="profile-details-card">
            <div class="card-header bg-white border-0 py-4 px-4">
              <h5 class="fw-bold text-dark m-0">Account Details</h5>
            </div>
            <div class="card-body p-4">
              <!-- Alerts -->
              <div v-if="successMessage" class="alert alert-success border-0 shadow-sm rounded-3 py-3 px-4 mb-4 d-flex align-items-center gap-2">
                <i class="bi bi-check-circle-fill"></i>
                <span>{{ successMessage }}</span>
              </div>
              <div v-if="errorMessage" class="alert alert-danger border-0 shadow-sm rounded-3 py-3 px-4 mb-4 d-flex align-items-center gap-2">
                <i class="bi bi-exclamation-triangle-fill"></i>
                <span>{{ errorMessage }}</span>
              </div>

              <!-- Input Forms -->
              <div class="mb-4">
                <label class="form-label fw-semibold text-secondary small">Full Name</label>
                <input type="text" class="form-control" v-model="name" />
              </div>

              <div class="mb-4">
                <label class="form-label fw-semibold text-secondary small">Email Address</label>
                <input type="email" class="form-control bg-light text-secondary" v-model="email" disabled />
                <span class="text-muted small mt-1 d-block" style="font-size: 0.75rem;">Contact support to alter primary email logs.</span>
              </div>

              <div class="mb-5">
                <label class="form-label fw-semibold text-secondary small">Phone Number</label>
                <input type="text" class="form-control" v-model="phone" />
              </div>

              <button class="btn btn-success w-100 py-2.5 rounded-pill fw-bold shadow-sm" @click="updateProfile">
                Save Profile Changes
              </button>
            </div>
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

const name = ref('')
const email = ref('')
const phone = ref('')
const successMessage = ref('')
const errorMessage = ref('')

onMounted(async () => {
  try {
    const response = await api.get('/trekker/profile')
    const user = response.data.user
    name.value = user.name
    email.value = user.email
    phone.value = user.phone || ''
  } catch (error) {
    console.error('Failed to load profile:', error)
  }
})

const updateProfile = async () => {
  successMessage.value = ''
  errorMessage.value = ''
  try {
    await api.put('/trekker/profile', {
      name: name.value,
      phone: phone.value,
    })
    successMessage.value = 'Profile updated successfully!'

    const user = JSON.parse(localStorage.getItem('user') || '{}')
    user.name = name.value
    localStorage.setItem('user', JSON.stringify(user))

  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Failed to update profile.'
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