<template>
  <div class="container-fluid">

    <nav class="navbar navbar-dark bg-success px-4">
      <span class="navbar-brand">TrekMate</span>
      <div>
        <router-link to="/trekker/dashboard" class="btn btn-outline-light btn-sm me-2">Dashboard</router-link>
        <router-link to="/trekker/browse" class="btn btn-outline-light btn-sm me-2">Browse Treks</router-link>
        <router-link to="/trekker/bookings" class="btn btn-outline-light btn-sm me-2">My Bookings</router-link>
        <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container mt-4">
      <div class="row justify-content-center">
        <div class="col-md-6">

          <div class="card shadow">
            <div class="card-header">My Profile</div>
            <div class="card-body">

              <div v-if="successMessage" class="alert alert-success">{{ successMessage }}</div>
              <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>

              <div class="mb-3">
                <label class="form-label">Full Name</label>
                <input type="text" class="form-control" v-model="name" />
              </div>

              <div class="mb-3">
                <label class="form-label">Email</label>
                <!-- Email change nahi ho sakta — isliye disabled -->
                <input type="email" class="form-control" v-model="email" disabled />
              </div>

              <div class="mb-3">
                <label class="form-label">Phone</label>
                <input type="text" class="form-control" v-model="phone" />
              </div>

              <button class="btn btn-success w-100" @click="updateProfile">
                Save Changes
              </button>

            </div>
          </div>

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

    // localStorage mein bhi name update karo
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