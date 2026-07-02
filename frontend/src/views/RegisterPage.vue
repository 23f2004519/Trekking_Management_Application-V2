<template>
    <div class="container mt-5">
        <div class="row justify-content-center">
            <div class="col-md-5">
                <div class="card shadow">
                    <div class="card-body p-4">

                        <h3 class="text-center mb-4">Create Trekker Account</h3>

                        <!-- Show error -->
                        <div v-if="errorMessage" class="alert alert-danger">
                            {{ errorMessage }}
                        </div>

                        <!-- Show success -->
                        <div v-if="successMessage" class="alert alert-success">
                            {{ successMessage }}
                        </div>

                        <form @submit.prevent="handleRegister">

                            <div class="mb-3">
                                <label class="form-label">Full Name</label>
                                <input
                                    type="text"
                                    class="form-control"
                                    v-model="name"
                                    placeholder="Enter your full name"
                                    required
                                >
                            </div>

                            <div class="mb-3">
                                <label class="form-label">Email</label>
                                <input
                                    type="email"
                                    class="form-control"
                                    v-model="email"
                                    placeholder="Enter your email"
                                    required
                                >
                            </div>

                            <div class="mb-3">
                                <label class="form-label">Phone</label>
                                <input
                                    type="text"
                                    class="form-control"
                                    v-model="phone"
                                    placeholder="Enter your phone number"
                                >
                            </div>

                            <div class="mb-3">
                                <label class="form-label">Password</label>
                                <input
                                    type="password"
                                    class="form-control"
                                    v-model="password"
                                    placeholder="Enter your password"
                                    required
                                >
                            </div>

                            <button
                                type="submit"
                                class="btn btn-success w-100"
                                :disabled="loading"
                            >
                                {{ loading ? "Registering..." : "Register" }}
                            </button>

                        </form>

                        <p class="text-center mt-3">
                            Already have an account?
                            <router-link to="/login">Login here</router-link>
                        </p>

                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref } from "vue"
import { useRouter } from "vue-router"
import api from "../services/api.js"

const router = useRouter()

// Form data
const name = ref("")
const email = ref("")
const phone = ref("")
const password = ref("")

// Messages
const errorMessage = ref("")
const successMessage = ref("")

const loading = ref(false)

const handleRegister = async () => {

    loading.value = true
    errorMessage.value = ""
    successMessage.value = ""

    try {

        // Send register request
        await api.post("/auth/register", {
            name: name.value,
            email: email.value,
            phone: phone.value,
            password: password.value
        })

        successMessage.value = "Account created successfully!"

        // Go to login page
        setTimeout(() => {
            router.push("/login")
        }, 2000)

    } catch (error) {

        errorMessage.value =
            error.response?.data?.message || "Registration failed."

    } finally {

        loading.value = false

    }
}
</script>