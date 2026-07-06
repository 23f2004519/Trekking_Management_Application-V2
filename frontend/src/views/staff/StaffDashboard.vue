<template>
  <div class="container-fluid">

    <nav class="navbar navbar-dark bg-dark px-4">
      <span class="navbar-brand">TrekMate Staff</span>
      <div>
        <span class="text-light me-3">Welcome, {{ staffName }}</span>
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
              <h6 class="card-title">Assigned Treks</h6>
              <h2>{{ dashboardData.assigned_treks_count }}</h2>
            </div>
          </div>
        </div>
        <div class="col-md-4">
          <div class="card text-white bg-success">
            <div class="card-body">
              <h6 class="card-title">Total Participants</h6>
              <h2>{{ dashboardData.total_participants }}</h2>
            </div>
          </div>
        </div>
        <div class="col-md-4">
          <div class="card text-white bg-warning">
            <div class="card-body">
              <h6 class="card-title">Ongoing Treks</h6>
              <h2>{{ dashboardData.ongoing_treks_count }}</h2>
            </div>
          </div>
        </div>
      </div>

      <!-- Assigned Treks Table -->
      <div class="card">
        <div class="card-header">My Assigned Treks</div>
        <div class="card-body">
          <div v-if="!dashboardData.assigned_treks || dashboardData.assigned_treks.length === 0">
            <p class="text-muted">No treks assigned yet.</p>
          </div>
          <table v-else class="table table-striped">
            <thead>
              <tr>
                <th>Name</th>
                <th>Location</th>
                <th>Dates</th>
                <th>Slots</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="trek in dashboardData.assigned_treks" :key="trek.id">
                <td>{{ trek.name }}</td>
                <td>{{ trek.location }}</td>
                <td>{{ trek.start_date || '-' }} to {{ trek.end_date || '-' }}</td>
                <td>{{ trek.available_slots }}/{{ trek.total_slots }}</td>
                <td>
                  <span class="badge"
                    :class="{
                      'bg-success': trek.status === 'open',
                      'bg-warning': trek.status === 'pending',
                      'bg-secondary': trek.status === 'closed',
                      'bg-info': trek.status === 'approved',
                      'bg-dark': trek.status === 'completed',
                    }">
                    {{ trek.status }}
                  </span>
                </td>
                <td>
                  <button class="btn btn-primary btn-sm" @click="openManageTrek(trek)">
                    Manage
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Manage Trek Modal -->
      <div v-if="selectedTrek" class="modal d-block" style="background: rgba(0,0,0,0.5);">
        <div class="modal-dialog modal-lg">
          <div class="modal-content">
            <div class="modal-header">
              <h5 class="modal-title">Manage Trek: {{ selectedTrek.name }}</h5>
              <button class="btn-close" @click="selectedTrek = null"></button>
            </div>
            <div class="modal-body">

              <!-- Update Status and Slots -->
              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label">Trek Status</label>
                  <select class="form-select" v-model="selectedTrek.status">
                    <option>approved</option>
                    <option>open</option>
                    <option>closed</option>
                    <option>completed</option>
                  </select>
                </div>
                <div class="col-md-6">
                  <label class="form-label">Available Slots</label>
                  <input type="number" class="form-control" v-model="selectedTrek.available_slots" />
                </div>
              </div>

              <button class="btn btn-primary mb-4" @click="updateTrek">Save Changes</button>

              <!-- Participants List -->
              <h6>Participants List</h6>
              <div v-if="participants.length === 0">
                <p class="text-muted">No participants yet.</p>
              </div>
              <table v-else class="table table-sm table-bordered">
                <thead>
                  <tr>
                    <th>Name</th>
                    <th>Email</th>
                    <th>People</th>
                    <th>Booking Date</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="booking in participants" :key="booking.id">
                    <td>{{ booking.user_name }}</td>
                    <td>{{ booking.user_email }}</td>
                    <td>{{ booking.num_people }}</td>
                    <td>{{ new Date(booking.booking_date).toLocaleDateString() }}</td>
                    <td>
                      <span class="badge bg-success">{{ booking.booking_status }}</span>
                    </td>
                  </tr>
                </tbody>
              </table>

            </div>
            <div class="modal-footer">
              <button class="btn btn-secondary" @click="selectedTrek = null">Close</button>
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

const staffName = ref('')
const dashboardData = ref({
  assigned_treks_count: 0,
  total_participants: 0,
  ongoing_treks_count: 0,
  assigned_treks: [],
})

const selectedTrek = ref(null)
const participants = ref([])

onMounted(async () => {
  try {
    const response = await api.get('/staff/dashboard')
    dashboardData.value = response.data
    staffName.value = response.data.staff_name
  } catch (error) {
    console.error('Failed to load staff dashboard:', error)
  }
})

const openManageTrek = async (trek) => {
  selectedTrek.value = { ...trek }
  try {
    const response = await api.get(`/staff/treks/${trek.id}`)
    participants.value = response.data.participants
  } catch (error) {
    console.error('Failed to fetch participants:', error)
  }
}

const updateTrek = async () => {
  try {
    await api.put(`/staff/treks/${selectedTrek.value.id}`, {
      status: selectedTrek.value.status,
      available_slots: selectedTrek.value.available_slots,
    })
    // Dashboard refresh karo
    const response = await api.get('/staff/dashboard')
    dashboardData.value = response.data
    selectedTrek.value = null
  } catch (error) {
    console.error('Failed to update trek:', error)
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>