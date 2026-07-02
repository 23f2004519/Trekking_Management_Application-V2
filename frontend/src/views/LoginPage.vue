<template>
  <div class="container mt-5">
    <div class="row justify-content-center">
      <div class="col-md-5">
        <div class="card shadow">
          <div class="card-body p-4">

            <h3 class="text-center mb-4">TrekMate Login</h3>

            <!-- Show error message -->
            <div v-if="errorMessage" class="alert alert-danger">
              {{ errorMessage }}
            </div>

            <form @submit.prevent="handleLogin">

              <div class="mb-3">
                <label class="form-label">Email</label>
                <input
                  type="email"
                  class="form-control"
                  v-model="email"
                  placeholder="Enter your email"
                  required
                />
              </div>

              <div class="mb-3">
                <label class="form-label">Password</label>
                <input
                  type="password"
                  class="form-control"
                  v-model="password"
                  placeholder="Enter your password"
                  required
                />
              </div>

              <!-- Disable button while request is in progress -->
              <button
                type="submit"
                class="btn btn-primary w-100"
                :disabled="loading"
              >
                {{ loading ? "Logging in..." : "Login" }}
              </button>

            </form>

            <!-- Only trekkers can register -->
            <p class="text-center mt-3">
              New here?
              <router-link to="/register">
                Register as Trekker
              </router-link>
            </p>

          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../services/api.js";

const router = useRouter();

// Reactive variables
const email = ref("");
const password = ref("");
const errorMessage = ref("");
const loading = ref(false);

const handleLogin = async () => {
  // Show loading state
  loading.value = true;
  errorMessage.value = "";

  try {
    // Send login request
    const response = await api.post("/auth/login", {
      email: email.value,
      password: password.value,
    });

    const { access_token, user } = response.data;

    // Save login details
    localStorage.setItem("token", access_token);
    localStorage.setItem("role", user.role);
    localStorage.setItem("user", JSON.stringify(user));

    // Open dashboard based on user role
    if (user.role === "admin") {
      router.push("/admin/dashboard");
    } else if (user.role === "staff") {
      router.push("/staff/dashboard");
    } else {
      router.push("/trekker/dashboard");
    }

  } catch (error) {
    // Show login error
    errorMessage.value =
      error.response?.data?.message || "Login failed. Please try again.";
  } finally {
    // Hide loading state
    loading.value = false;
  }
};
</script>