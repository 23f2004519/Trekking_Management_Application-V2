<template>
  <div class="dashboard-layout" id="staff-portal-layout">
    <!-- Sidebar -->
    <aside class="sidebar" id="staff-sidebar">
      <!-- Sidebar Header -->
      <div class="sidebar-header">
        <div class="logo-container">
          <i class="bi bi-compass-fill text-white fs-4"></i>
        </div>
        <div>
          <h5 class="brand-title">TrekMate</h5>
          <span class="portal-badge">Staff Portal</span>
        </div>
      </div>

      <!-- Navigation Links -->
      <nav class="sidebar-nav">
        <ul class="sidebar-menu">
          <li class="menu-item">
            <router-link to="/staff/dashboard" class="sidebar-link">
              <i class="bi bi-grid-1x2-fill"></i>
              <span>Dashboard</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/staff/treks" class="sidebar-link">
              <i class="bi bi-map-fill"></i>
              <span>My Treks</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/staff/participants" class="sidebar-link">
              <i class="bi bi-people-fill"></i>
              <span>Participants</span>
            </router-link>
          </li>
          <li class="menu-item">
            <router-link to="/staff/profile" class="sidebar-link active">
              <i class="bi bi-person-fill"></i>
              <span>Profile</span>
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
    <main class="main-content" id="staff-main-content">
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <h1 class="page-title">My Profile</h1>
          <p class="page-subtitle">Manage your personal information, contact number, and expertise details.</p>
        </div>
        <div class="profile-pill">
          <div class="profile-avatar">
            {{ name ? name.charAt(0).toUpperCase() : 'S' }}
          </div>
          <div class="profile-info">
            <div class="profile-name">{{ name }}</div>
            <div class="profile-role">Staff Portal</div>
          </div>
        </div>
      </header>

      <!-- Profile Settings Form -->
      <div class="row">
        <div class="col-xl-6 col-lg-8">
          <div class="profile-details-card" id="profile-details-card">
            <div class="card-header bg-white border-0 py-4 px-4 pb-0">
              <h5 class="fw-bold text-dark m-0">Account Details</h5>
            </div>
            
            <div class="card-body p-4">
              <!-- Alerts -->
              <div v-if="successMessage" class="alert alert-success d-flex align-items-center gap-2">
                <i class="bi bi-check-circle-fill"></i>
                <span>{{ successMessage }}</span>
              </div>
              <div v-if="errorMessage" class="alert alert-danger d-flex align-items-center gap-2">
                <i class="bi bi-exclamation-triangle-fill"></i>
                <span>{{ errorMessage }}</span>
              </div>

              <!-- Input Forms -->
              <div class="form-group mb-4">
                <label class="form-label-custom">Full Name</label>
                <input type="text" class="form-control" v-model="name" />
              </div>

              <div class="form-group mb-4">
                <label class="form-label-custom">Email Address</label>
                <input type="email" class="form-control bg-light text-secondary" v-model="email" disabled />
                <span class="form-tip">Primary login email cannot be changed.</span>
              </div>

              <div class="form-group mb-5">
                <label class="form-label-custom">Phone Number</label>
                <input type="text" class="form-control" v-model="phone" />
              </div>

              <button class="btn-save-profile" @click="updateProfile">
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
// Imports
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

// Router
const router = useRouter()

// Reactive Variables
const name = ref('')
const email = ref('')
const phone = ref('')
const successMessage = ref('')
const errorMessage = ref('')

// Lifecycle Hooks
onMounted(async () => {
  try {
    const response = await api.get('/staff/profile')
    const user = response.data.user
    name.value = user.name
    email.value = user.email
    phone.value = user.phone || ''
  } catch (error) {
    console.error('Failed to load profile:', error)
    // Fallback to localStorage if API fails
    const user = JSON.parse(localStorage.getItem('user') || '{}')
    name.value = user.name || ''
    email.value = user.email || ''
    phone.value = user.phone || ''
  }
})

// Event Handlers
const updateProfile = async () => {
  errorMessage.value = ''
  successMessage.value = ''
  try {
    await api.put('/staff/profile', {
      name: name.value,
      phone: phone.value,
    })
    successMessage.value = 'Profile updated successfully!'

    // Update LocalStorage user details
    const user = JSON.parse(localStorage.getItem('user') || '{}')
    user.name = name.value
    user.phone = phone.value
    localStorage.setItem('user', JSON.stringify(user))
  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Failed to update profile details.'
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

/* Profile Card */
.profile-details-card {
  background-color: #ffffff;
  border: 0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border-radius: 1rem;
  overflow: hidden;
  margin-bottom: 2rem;
}

.form-label-custom {
  font-weight: 700;
  color: #495057;
  font-size: 0.75rem;
  text-transform: uppercase;
  margin-bottom: 0.5rem;
  display: block;
}

.form-tip {
  color: #6c757d;
  font-size: 0.75rem;
  margin-top: 0.25rem;
  display: block;
}

.btn-save-profile {
  width: 100%;
  padding: 0.75rem;
  border-radius: 50rem;
  font-weight: 700;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  background-color: #198754;
  border: 1px solid #198754;
  color: #ffffff;
  transition: all 0.2s;
}

.btn-save-profile:hover {
  background-color: #157347;
  border-color: #146c43;
}

/* Alerts */
.alert {
  border: 0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border-radius: 0.5rem;
  padding: 1rem;
  margin-bottom: 1.5rem;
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
