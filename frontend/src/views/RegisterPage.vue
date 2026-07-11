<template>
  <div class="register-page">

    <!-- Background Overlay -->
    <div class="register-overlay">

      <div class="register-card">

        <div class="register-header">


          <h3>Create Trekker Account</h3>

          <p class="register-subtitle">
            Join TrekMate and start your trekking journey.
          </p>

        </div>

        <!-- Error -->
        <div
          v-if="errorMessage"
          class="alert alert-danger"
        >
          {{ errorMessage }}
        </div>

        <!-- Success -->
        <div
          v-if="successMessage"
          class="alert alert-success"
        >
          {{ successMessage }}
        </div>

        <form @submit.prevent="handleRegister">

          <!-- Name -->

          <div class="mb-2">

            <label class="form-label">
              Full Name
            </label>

            <input
              type="text"
              class="form-control"
              v-model="name"
              placeholder="Enter your full name"
              required
            >

          </div>

          <!-- Email -->

          <div class="mb-2">

            <label class="form-label">
              Email Address
            </label>

            <input
              type="email"
              class="form-control"
              v-model="email"
              placeholder="Enter your email"
              required
            >

          </div>

          <!-- Phone -->

          <div class="mb-2">

            <label class="form-label">
              Phone Number
            </label>

            <input
              type="text"
              class="form-control"
              v-model="phone"
              placeholder="Enter your phone number"
            >

          </div>

          <!-- Password -->

          <div class="mb-2">

            <label class="form-label">
              Password
            </label>

            <input
              type="password"
              class="form-control"
              v-model="password"
              placeholder="Create a password"
              required
            >

          </div>

          <!-- Confirm Password -->

          <div class="mb-3">

            <label class="form-label">
              Confirm Password
            </label>

            <input
              type="password"
              class="form-control"
              v-model="confirmPassword"
              placeholder="Confirm password"
              required
            >

          </div>

          <button
            class="btn btn-success register-btn w-100"
            :disabled="loading"
          >

            {{ loading ? "Creating Account..." : "Create Account" }}

          </button>

        </form>

        <div class="login-link">

          Already have an account?

          <router-link to="/login">
            Sign In
          </router-link>

        </div>

        <div class="register-note">

          Registration is available only for trekkers.
          Staff and administrator accounts are created by the system administrator.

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

// Form Data
const name = ref("");
const email = ref("");
const phone = ref("");
const password = ref("");
const confirmPassword = ref("");

// Messages
const errorMessage = ref("");
const successMessage = ref("");

const loading = ref(false);

const handleRegister = async () => {

  errorMessage.value = "";
  successMessage.value = "";

  // Check Password Match
  if (password.value !== confirmPassword.value) {
    errorMessage.value = "Passwords do not match.";
    return;
  }

  loading.value = true;

  try {

    await api.post("/auth/register", {
      name: name.value,
      email: email.value,
      phone: phone.value,
      password: password.value,
    });

    successMessage.value =
      "Account created successfully! Redirecting to login...";

    // Clear Form
    name.value = "";
    email.value = "";
    phone.value = "";
    password.value = "";
    confirmPassword.value = "";

    setTimeout(() => {
      router.push("/login");
    }, 1800);

  } catch (error) {

    errorMessage.value =
      error.response?.data?.message ||
      "Registration failed. Please try again.";

  } finally {

    loading.value = false;

  }
};
</script>


<style scoped>

/* Register Page */

.register-page{

    min-height:100vh;

    background:
        linear-gradient(
            rgba(12,28,22,.74),
            rgba(20,48,35,.74)
        ),
        url("../assets/images/trekmate-hero.png");

    background-size:cover;
    background-position:center;
    background-repeat:no-repeat;

    display:flex;
    justify-content:center;
    align-items:center;

    padding:50px 20px;
}


/*   Register Overlay */

.register-overlay{

    width:100%;

    display:flex;

    justify-content:center;

    align-items:center;
}


/* register card */

.register-card{

    width:100%;
    max-width:720px;

    background:#ffffff;

    border-radius:24px;

    padding:42px 54px;

    position:relative;

    overflow:hidden;

    box-shadow:
        0 22px 60px rgba(0,0,0,.22);

    animation:fadeUp .6s ease;
}


/* Top Green Border */

.register-card::before{

    content:"";

    position:absolute;

    left:0;
    top:0;

    width:100%;
    height:5px;

    background:linear-gradient(
        90deg,
        #198754,
        #3ecf74
    );
}


/* Header */

.register-header{

    text-align:center;

    margin-bottom:28px;
}

.register-header h3{

    font-size:36px;

    font-weight:700;

    margin-bottom:8px;

    color:#222;

    line-height:1.2;
}

.register-header p{

    color:#6c757d;

    font-size:16px;

    margin:0;
}


/* Alert */

.alert{

    border-radius:12px;

    margin-bottom:18px;
}


/* Label */

.form-label{

    font-weight:600;

    font-size:15px;

    color:#222;

    margin-bottom:6px;
}


/* Input */

.form-control{

    height:52px;

    border-radius:12px;

    border:1px solid #d7dde5;

    padding:0 16px;

    font-size:15px;

    transition:.25s;

    box-shadow:none;
}

.form-control::placeholder{

    color:#9aa2a8;
}

.form-control:focus{

    border-color:#198754;

    box-shadow:
        0 0 0 .18rem rgba(25,135,84,.12);
}


/* Button */ 

.register-btn{

    height:54px;

    border-radius:12px;

    font-size:17px;

    font-weight:600;

    margin-top:8px;

    transition:.25s;
}

.register-btn:hover{

    transform:translateY(-2px);

    box-shadow:
        0 10px 25px rgba(25,135,84,.30);
}


/* link */ 

.login-link{

    text-align:center;

    margin-top:20px;

    font-size:15px;

    color:#666;
}

.login-link a{

    color:#198754;

    font-weight:600;

    text-decoration:none;
}

.login-link a:hover{

    text-decoration:underline;
}


/* Note */

.register-note{

    margin-top:18px;

    background:#f5faf7;

    border-left:4px solid #198754;

    border-radius:12px;

    padding:14px 16px;

    color:#555;

    font-size:14px;

    line-height:1.5;
}


/* Animation */

@keyframes fadeUp{

    from{

        opacity:0;

        transform:translateY(25px);
    }

    to{

        opacity:1;

        transform:translateY(0);
    }

}


/* Responsive */


@media(max-width:768px){

.register-page{

    padding:30px 15px;
}

.register-card{

    max-width:100%;

    padding:32px 24px;
}

.register-header h3{

    font-size:30px;
}

.register-header p{

    font-size:15px;
}

.form-control{

    height:50px;
}

.register-btn{

    height:52px;
}

}
</style>