<template>
  <div class="container-fluid">

    <nav class="navbar navbar-dark bg-success px-4">
      <span class="navbar-brand">TrekMate</span>
      <div>
        <router-link to="/trekker/dashboard" class="btn btn-outline-light btn-sm me-2">Dashboard</router-link>
        <router-link to="/trekker/bookings" class="btn btn-outline-light btn-sm me-2">My Bookings</router-link>
        <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container mt-4">

      <h4 class="mb-4">Browse Available Treks</h4>

      <!-- Search and Filter -->
      <div class="row mb-4">
        <div class="col-md-4">
          <input
            type="text"
            class="form-control"
            v-model="searchQuery"
            placeholder="Search by name or location..."
            @input="fetchTreks"
          />
        </div>
        <div class="col-md-3">
          <select class="form-select" v-model="difficultyFilter" @change="fetchTreks">
            <option value="">All Difficulties</option>
            <option>Easy</option>
            <option>Moderate</option>
            <option>Hard</option>
          </select>
        </div>
      </div>

      <!-- Success/Error messages -->
      <div v-if="successMessage" class="alert alert-success">{{ successMessage }}</div>
      <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>

      <!-- Treks Cards -->
      <div v-if="treks.length === 0">
        <p class="text-muted">No treks available right now.</p>
      </div>

      <div class="row">
        <div class="col-md-4 mb-4" v-for="trek in treks" :key="trek.id">
          <div class="card h-100 shadow-sm">
            <div class="card-body">
              <h5 class="card-title">{{ trek.name }}</h5>
              <p class="text-muted mb-1">{{ trek.location }}</p>
              <p class="mb-1">
                <span class="badge bg-info me-1">{{ trek.difficulty }}</span>
                <span class="badge bg-secondary">{{ trek.duration_days }} days</span>
              </p>
              <p class="mb-1">Slots Left: <strong>{{ trek.available_slots }}</strong></p>
              <p class="mb-1">Price: <strong>Rs. {{ trek.price }}</strong></p>
              <p class="text-muted small">{{ trek.description }}</p>
            </div>
            <div class="card-footer">
              <button
                class="btn btn-success w-100"
                @click="openBookingModal(trek)"
                :disabled="trek.available_slots === 0">
                {{ trek.available_slots === 0 ? 'Full' : 'Book Now' }}
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Booking Modal -->
      <div v-if="selectedTrek" class="modal d-block" style="background: rgba(0,0,0,0.5);">
        <div class="modal-dialog">
          <div class="modal-content">
            <div class="modal-header">
              <h5 class="modal-title">Book: {{ selectedTrek.name }}</h5>
              <button class="btn-close" @click="selectedTrek = null"></button>
            </div>
            <div class="modal-body">
              <p>Location: {{ selectedTrek.location }}</p>
              <p>Price per person: Rs. {{ selectedTrek.price }}</p>
              <p>Available Slots: {{ selectedTrek.available_slots }}</p>

              <div class="mb-3">
                <label class="form-label">Number of People</label>
                <input
                  type="number"
                  class="form-control"
                  v-model="numPeople"
                  min="1"
                  :max="selectedTrek.available_slots"
                />
              </div>

              <p class="fw-bold">
                Total Amount: Rs. {{ selectedTrek.price * numPeople }}
              </p>
            </div>
            <div class="modal-footer">
              <button class="btn btn-secondary" @click="selectedTrek = null">Cancel</button>
              <button class="btn btn-success" @click="confirmBooking">Confirm Booking</button>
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

const treks = ref([])
const searchQuery = ref('')
const difficultyFilter = ref('')
const selectedTrek = ref(null)
const numPeople = ref(1)
const successMessage = ref('')
const errorMessage = ref('')

onMounted(async () => {
  await fetchTreks()
})

const fetchTreks = async () => {
  try {
    // Query params se search aur filter bhejo
    const params = {}
    if (searchQuery.value) params.search = searchQuery.value
    if (difficultyFilter.value) params.difficulty = difficultyFilter.value

    const response = await api.get('/trekker/treks', { params })
    treks.value = response.data.treks
  } catch (error) {
    console.error('Failed to fetch treks:', error)
  }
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
    // Treks refresh karne pe — available slots update honge
    await fetchTreks()
  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Booking failed.'
    selectedTrek.value = null
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>