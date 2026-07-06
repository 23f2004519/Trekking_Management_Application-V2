<template>
  <div class="container-fluid">

    <nav class="navbar navbar-dark bg-dark px-4">
      <span class="navbar-brand">TrekMate Admin</span>
      <div>
        <router-link to="/admin/dashboard" class="btn btn-outline-light btn-sm me-2">Dashboard</router-link>
        <router-link to="/admin/treks" class="btn btn-outline-light btn-sm me-2">Treks</router-link>
        <router-link to="/admin/staff" class="btn btn-outline-light btn-sm me-2">Staff</router-link>
        <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container mt-4">

      <h4 class="mb-4">Manage Users (Trekkers)</h4>

      <!-- Search bar -->
      <div class="mb-3">
        <input
          type="text"
          class="form-control"
          v-model="searchQuery"
          placeholder="Search by name or email..."
        />
      </div>

      <div class="card">
        <div class="card-header">All Trekkers</div>
        <div class="card-body">
          <div v-if="filteredUsers.length === 0">
            <p class="text-muted">No users found.</p>
          </div>
          <table v-else class="table table-striped">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>Phone</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="user in filteredUsers" :key="user.id">
                <td>{{ user.id }}</td>
                <td>{{ user.name }}</td>
                <td>{{ user.email }}</td>
                <td>{{ user.phone || '-' }}</td>
                <td>
                  <span class="badge" :class="user.is_active ? 'bg-success' : 'bg-danger'">
                    {{ user.is_active ? 'Active' : 'Blacklisted' }}
                  </span>
                </td>
                <td>
                  <button
                    class="btn btn-sm"
                    :class="user.is_active ? 'btn-danger' : 'btn-success'"
                    @click="toggleUserStatus(user.id)">
                    {{ user.is_active ? 'Blacklist' : 'Activate' }}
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
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../services/api.js'

const router = useRouter()
const users = ref([])
const searchQuery = ref('')

// computed — searchQuery change hone par automatically filter hoga
// Yeh ek derived value hai — users list pe based hai
const filteredUsers = computed(() => {
  if (!searchQuery.value) return users.value
  const query = searchQuery.value.toLowerCase()
  return users.value.filter(
    (u) => u.name.toLowerCase().includes(query) || u.email.toLowerCase().includes(query) || u.id.toString().includes(query)
  )
})

onMounted(async () => {
  await fetchUsers()
})

const fetchUsers = async () => {
  try {
    const response = await api.get('/admin/users')
    users.value = response.data.users
  } catch (error) {
    console.error('Failed to fetch users:', error)
  }
}

const toggleUserStatus = async (userId) => {
  try {
    await api.put(`/admin/users/${userId}/toggle-active`)
    await fetchUsers()
  } catch (error) {
    console.error('Failed to toggle user status:', error)
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('role')
  localStorage.removeItem('user')
  router.push('/login')
}
</script>