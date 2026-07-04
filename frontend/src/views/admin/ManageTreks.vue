
<template>
  <div class="container-fluid">

    <!-- Navbar -->
    <nav class="navbar navbar-dark bg-dark px-4">
      <span class="navbar-brand">TrekMate Admin</span>
      <div>
        <router-link to="/admin/dashboard" class="btn btn-outline-light btn-sm me-2">
          Dashboard
        </router-link>
        <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container mt-4">

      <div class="d-flex justify-content-between align-items-center mb-4">
        <h4>Manage Treks</h4>
        <button class="btn btn-primary" @click="showForm = !showForm">
          {{ showForm ? 'Cancel' : '+ Add New Trek' }}
        </button>
      </div>

      <!-- Create Trek Form — sirf tab dikhega jab showForm true ho -->
      <div v-if="showForm" class="card mb-4">
        <div class="card-header">Create New Trek</div>
        <div class="card-body">
          <div class="row">
            <div class="col-md-6 mb-3">
              <label class="form-label">Trek Name</label>
              <input type="text" class="form-control" v-model="newTrek.name" />
            </div>
            <div class="col-md-6 mb-3">
              <label class="form-label">Location</label>
              <input type="text" class="form-control" v-model="newTrek.location" />
            </div>
            <div class="col-md-4 mb-3">
              <label class="form-label">Difficulty</label>
              <select class="form-select" v-model="newTrek.difficulty">
                <option>Easy</option>
                <option>Moderate</option>
                <option>Hard</option>
              </select>
            </div>
            <div class="col-md-4 mb-3">
              <label class="form-label">Duration (days)</label>
              <input type="number" class="form-control" v-model="newTrek.duration_days" />
            </div>
            <div class="col-md-4 mb-3">
              <label class="form-label">Price (INR)</label>
              <input type="number" class="form-control" v-model="newTrek.price" />
            </div>
            <div class="col-md-4 mb-3">
              <label class="form-label">Total Slots</label>
              <input type="number" class="form-control" v-model="newTrek.total_slots" />
            </div>
            <div class="col-md-4 mb-3">
              <label class="form-label">Start Date</label>
              <input type="date" class="form-control" v-model="newTrek.start_date" />
            </div>
            <div class="col-md-4 mb-3">
              <label class="form-label">End Date</label>
              <input type="date" class="form-control" v-model="newTrek.end_date" />
            </div>
            <div class="col-12 mb-3">
              <label class="form-label">Description</label>
              <textarea class="form-control" v-model="newTrek.description" rows="3"></textarea>
            </div>
          </div>

          <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>

          <button class="btn btn-success" @click="createTrek">Create Trek</button>
        </div>
      </div>

      <!-- Treks Table -->
      <div class="card">
        <div class="card-header">All Treks</div>
        <div class="card-body">
          <div v-if="treks.length === 0">
            <p class="text-muted">No treks found. Add one above.</p>
          </div>
          <table v-else class="table table-striped">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Location</th>
                <th>Difficulty</th>
                <th>Slots</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="trek in treks" :key="trek.id">
                <td>{{ trek.id }}</td>
                <td>{{ trek.name }}</td>
                <td>{{ trek.location }}</td>
                <td>{{ trek.difficulty }}</td>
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
                  <button
                    class="btn btn-warning btn-sm me-2"
                    @click="openEditModal(trek)">
                    Edit
                  </button>
                  <button
                    class="btn btn-danger btn-sm"
                    @click="deleteTrek(trek.id)">
                    Delete
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Edit Trek Modal -->
      <div v-if="editTrek" class="modal d-block" style="background: rgba(0,0,0,0.5);">
        <div class="modal-dialog">
          <div class="modal-content">
            <div class="modal-header">
              <h5 class="modal-title">Edit Trek</h5>
              <button class="btn-close" @click="editTrek = null"></button>
            </div>
            <div class="modal-body">
              <div class="mb-3">
                <label class="form-label">Trek Name</label>
                <input type="text" class="form-control" v-model="editTrek.name" />
              </div>
              <div class="mb-3">
                <label class="form-label">Location</label>
                <input type="text" class="form-control" v-model="editTrek.location" />
              </div>
              <div class="mb-3">
                <label class="form-label">Status</label>
                <select class="form-select" v-model="editTrek.status">
                  <option>pending</option>
                  <option>approved</option>
                  <option>open</option>
                  <option>closed</option>
                  <option>completed</option>
                </select>
              </div>
              <div class="mb-3">
                <label class="form-label">Price</label>
                <input type="number" class="form-control" v-model="editTrek.price" />
              </div>
              <div class="mb-3">
                <label class="form-label">Assign Staff</label>
                <select class="form-select" v-model="editTrek.assigned_staff_id">
                  <option :value="null">-- No Staff Assigned --</option>
                  <option v-for="staff in staffList" :key="staff.id" :value="staff.id">
                    {{ staff.name }} ({{ staff.specialization || 'General' }})
                  </option>
                </select>
              </div>
              <div class="mb-3">
                <label class="form-label">Total Slots</label>
                <input type="number" class="form-control" v-model="editTrek.total_slots" />
              </div>
            </div>
            <div class="modal-footer">
              <button class="btn btn-secondary" @click="editTrek = null">Cancel</button>
              <button class="btn btn-primary" @click="updateTrek">Save Changes</button>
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
const showForm = ref(false)
const errorMessage = ref('')
const editTrek = ref(null)

// New trek form
const newTrek = ref({
  name: '',
  location: '',
  difficulty: 'Moderate',
  duration_days: '',
  price: '',
  total_slots: 20,
  start_date: '',
  end_date: '',
  description: '',
})


onMounted(async () => {
  await fetchTreks()
  await fetchStaff()
})

const staffList = ref([])

const fetchStaff = async () => {
  try {
    const response = await api.get('/admin/staff')
    staffList.value = response.data.staff
  } catch (error) {
    console.error('Failed to fetch staff:', error)
  }
}

const fetchTreks = async () => {
  try {
    const response = await api.get('/admin/treks')
    treks.value = response.data.treks
  } catch (error) {
    console.error('Failed to fetch treks:', error)
  }
}

const createTrek = async () => {
  errorMessage.value = ''
  try {
    await api.post('/admin/treks', newTrek.value)
    showForm.value = false
    // Form reset 
    newTrek.value = {
      name: '', location: '', difficulty: 'Moderate',
      duration_days: '', price: '', total_slots: 20,
      start_date: '', end_date: '', description: '',
    }
    // Treks list refresh 
    await fetchTreks()
  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Failed to create trek.'
  }
}

const openEditModal = (trek) => {
  // Trek ka copy banao — original data change na ho jab tak save na karein
  editTrek.value = { ...trek }
}

const updateTrek = async () => {
  try {
    await api.put(`/admin/treks/${editTrek.value.id}`, editTrek.value)
    editTrek.value = null
    await fetchTreks()
  } catch (error) {
    console.error('Failed to update trek:', error)
  }
}

const deleteTrek = async (trekId) => {
  if (!confirm('Are you sure you want to delete this trek?')) return
  try {
    await api.delete(`/admin/treks/${trekId}`)
    await fetchTreks()
  } catch (error) {
    console.error('Failed to delete trek:', error)
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>