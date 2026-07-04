<template>
  <div class="container-fluid">

    <nav class="navbar navbar-dark bg-dark px-4">
      <span class="navbar-brand">TrekMate Admin</span>
      <div>
        <router-link to="/admin/dashboard" class="btn btn-outline-light btn-sm me-2">Dashboard</router-link>
        <router-link to="/admin/treks" class="btn btn-outline-light btn-sm me-2">Treks</router-link>
        <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container mt-4">

      <div class="d-flex justify-content-between align-items-center mb-4">
        <h4>Manage Trekking Staff</h4>
        <button class="btn btn-primary" @click="showForm = !showForm">
          {{ showForm ? 'Cancel' : '+ Create New Staff' }}
        </button>
      </div>

      <!-- Create Staff Form -->
      <div v-if="showForm" class="card mb-4">
        <div class="card-header">Create New Staff</div>
        <div class="card-body">
          <div class="row">
            <div class="col-md-6 mb-3">
              <label class="form-label">Full Name</label>
              <input type="text" class="form-control" v-model="newStaff.name" />
            </div>
            <div class="col-md-6 mb-3">
              <label class="form-label">Email</label>
              <input type="email" class="form-control" v-model="newStaff.email" />
            </div>
            <div class="col-md-6 mb-3">
              <label class="form-label">Password</label>
              <input type="password" class="form-control" v-model="newStaff.password" />
            </div>
            <div class="col-md-6 mb-3">
              <label class="form-label">Phone</label>
              <input type="text" class="form-control" v-model="newStaff.phone" />
            </div>
            <div class="col-md-6 mb-3">
              <label class="form-label">Experience</label>
              <input type="text" class="form-control" v-model="newStaff.experience" placeholder="e.g. 5 years" />
            </div>
            <div class="col-md-6 mb-3">
              <label class="form-label">Specialization</label>
              <input type="text" class="form-control" v-model="newStaff.specialization" placeholder="e.g. High Altitude" />
            </div>
          </div>

          <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>
          <div v-if="successMessage" class="alert alert-success">{{ successMessage }}</div>

          <button class="btn btn-success" @click="createStaff">Create Staff</button>
        </div>
      </div>

      <!-- Staff Table -->
      <div class="card">
        <div class="card-header">All Staff Members</div>
        <div class="card-body">
          <div v-if="staffList.length === 0">
            <p class="text-muted">No staff members yet.</p>
          </div>
          <table v-else class="table table-striped">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>Phone</th>
                <th>Experience</th>
                <th>Specialization</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="staff in staffList" :key="staff.id">
                <td>{{ staff.id }}</td>
                <td>{{ staff.name }}</td>
                <td>{{ staff.email }}</td>
                <td>{{ staff.phone || '-' }}</td>
                <td>{{ staff.experience || '-' }}</td>
                <td>{{ staff.specialization || '-' }}</td>
                <td>
                  <span class="badge" :class="staff.status === 'active' ? 'bg-success' : 'bg-danger'">
                    {{ staff.status }}
                  </span>
                </td>
                <td>
                  <button
                    class="btn btn-sm"
                    :class="staff.status === 'active' ? 'btn-danger' : 'btn-success'"
                    @click="toggleStaffStatus(staff.user_id)">
                    {{ staff.status === 'active' ? 'Blacklist' : 'Activate' }}
                  </button>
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

const staffList = ref([])
const showForm = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

const newStaff = ref({
  name: '',
  email: '',
  password: '',
  phone: '',
  experience: '',
  specialization: '',
})

onMounted(async () => {
  await fetchStaff()
})

const fetchStaff = async () => {
  try {
    const response = await api.get('/admin/staff')
    staffList.value = response.data.staff
  } catch (error) {
    console.error('Failed to fetch staff:', error)
  }
}

const createStaff = async () => {
  errorMessage.value = ''
  successMessage.value = ''
  try {
    await api.post('/admin/staff', newStaff.value)
    successMessage.value = 'Staff created successfully!'
    newStaff.value = { name: '', email: '', password: '', phone: '', experience: '', specialization: '' }
    showForm.value = false
    await fetchStaff()
  } catch (error) {
    errorMessage.value = error.response?.data?.message || 'Failed to create staff.'
  }
}

const toggleStaffStatus = async (userId) => {
  try {
    await api.put(`/admin/users/${userId}/toggle-active`)
    await fetchStaff()
  } catch (error) {
    console.error('Failed to toggle status:', error)
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>