<template>
  <div class="login-page">

    <div class="container-fluid px-0">
      <div class="row g-0">

        <!-- LEFT HERO -->
        <div class="col-lg-7 hero-section">
          <div class="hero-content">

            <div class="brand mb-5">
              <div class="brand-logo">
                <i class="bi bi-tree-fill"></i>
              </div>
              <div>
                <h1 class="brand-title">TrekMate</h1>
                <p class="brand-subtitle">Trekking Management Application</p>
              </div>
            </div>

            <h2 class="hero-title">
              Explore Mountains.<br>Create Memories.
            </h2>

            <p class="hero-description">
              Discover breathtaking trekking destinations,
              manage bookings effortlessly and enjoy safe,
              memorable adventures with TrekMate.
            </p>

            <div class="hero-features">
              <div class="feature">
                <i class="bi bi-check-circle-fill"></i>
                <span>Verified Trek Organizers</span>
              </div>
              <div class="feature">
                <i class="bi bi-check-circle-fill"></i>
                <span>Easy Online Booking</span>
              </div>
              <div class="feature">
                <i class="bi bi-check-circle-fill"></i>
                <span>Real-Time Trek Updates</span>
              </div>
              <div class="feature">
                <i class="bi bi-check-circle-fill"></i>
                <span>Booking History & Reports</span>
              </div>
            </div>

          </div>
        </div>

        <!-- RIGHT LOGIN -->
        <div class="col-lg-5 login-section">
          <div class="login-card">

            <div class="text-center mb-4">
              <div class="login-icon">
                <i class="bi bi-person-circle"></i>
              </div>
              <h2 class="fw-bold mt-3">Welcome Back</h2>
              <p class="text-muted">Login to continue your trekking journey</p>
            </div>

            <div v-if="errorMessage" class="alert alert-danger">
              {{ errorMessage }}
            </div>

            <form @submit.prevent="handleLogin">
              <div class="mb-3">
                <label class="form-label">Email Address</label>
                <div class="input-group">
                  <span class="input-group-text">
                    <i class="bi bi-envelope-fill"></i>
                  </span>
                  <input
                    type="email"
                    class="form-control"
                    placeholder="Enter your email"
                    v-model="email"
                    required
                  >
                </div>
              </div>

              <div class="mb-4">
                <label class="form-label">Password</label>
                <div class="input-group">
                  <span class="input-group-text">
                    <i class="bi bi-lock-fill"></i>
                  </span>
                  <input
                    type="password"
                    class="form-control"
                    placeholder="Enter your password"
                    v-model="password"
                    required
                  >
                </div>
              </div>

              <button class="btn btn-success login-btn w-100" :disabled="loading">
                <span v-if="loading">Logging in...</span>
                <span v-else>
                  <i class="bi bi-box-arrow-in-right me-2"></i>Login
                </span>
              </button>
            </form>

            <hr class="my-4">

            <p class="text-center mb-0">
              New Trekker?
              <router-link to="/register" class="fw-semibold text-decoration-none text-success">
                Create Account
              </router-link>
            </p>

          </div>
        </div>

      </div>
    </div>

    <!-- ROLES SECTION -->
    <section class="roles-section">
      <div class="container">

        <div class="text-center mb-5">
          <span class="section-badge">Welcome to TrekMate</span>
          <h2 class="fw-bold mt-3">Choose Your Role</h2>
          <p class="text-muted fs-5">Select your role below to continue your trekking journey.</p>
        </div>

        <div class="row g-4">

          <div class="col-lg-4">
            <div class="role-card">
              <div class="role-icon">
                <i class="bi bi-shield-lock-fill"></i>
              </div>
              <h4>Administrator</h4>
              <p>Manage treks, users, staff members and application reports.</p>
              <div class="role-link">
                Continue as Admin <i class="bi bi-arrow-right-short"></i>
              </div>
            </div>
          </div>

          <div class="col-lg-4">
            <div class="role-card">
              <div class="role-icon">
                <i class="bi bi-person-badge-fill"></i>
              </div>
              <h4>Trek Staff</h4>
              <p>Coordinate trekking groups and update assigned trek activities.</p>
              <div class="role-link">
                Continue as Staff <i class="bi bi-arrow-right-short"></i>
              </div>
            </div>
          </div>

          <div class="col-lg-4">
            <div class="role-card">
              <div class="role-icon">
                <i class="bi bi-person-walking"></i>
              </div>
              <h4>Trekker</h4>
              <p>Discover treks, make bookings and manage your trekking journey.</p>
              <div class="role-link">
                Start Exploring <i class="bi bi-arrow-right-short"></i>
              </div>
            </div>
          </div>

        </div>
      </div>
    </section>

    <!-- FOOTER -->
    <footer class="site-footer">
      <div class="container">
        <div class="row gy-4">

          <div class="col-lg-4">
            <h4 class="footer-logo">
              <i class="bi bi-tree-fill me-2 text-success"></i>TrekMate
            </h4>
            <p class="footer-text">
              TrekMate is a trekking management platform that helps administrators,
              staff members and trekkers manage trekking activities efficiently.
            </p>
          </div>

          <div class="col-lg-4">
            <h5 class="text-white mb-3">Quick Links</h5>
            <ul class="footer-links">
              <li><router-link to="/">Home</router-link></li>
              <li><router-link to="/register">Register</router-link></li>
              <li><router-link to="/login">Login</router-link></li>
            </ul>
          </div>

          <div class="col-lg-4">
            <h5 class="text-white mb-3">Project Information</h5>
            <p class="footer-text">
              Modern Application Development II<br>
              IIT Madras BS Degree Programme
            </p>
            <div class="social-icons mt-3">
              <i class="bi bi-github"></i>
              <i class="bi bi-envelope-fill"></i>
              <i class="bi bi-telephone-fill"></i>
            </div>
          </div>

        </div>

        <hr class="footer-hr">

        <div class="text-center copyright">
          © 2026 TrekMate. All Rights Reserved.
        </div>
      </div>
    </footer>

  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../services/api.js";

const router = useRouter();
const email = ref("");
const password = ref("");
const errorMessage = ref("");
const loading = ref(false);

const handleLogin = async () => {
  loading.value = true;
  errorMessage.value = "";
  try {
    const response = await api.post("/auth/login", {
      email: email.value,
      password: password.value,
    });
    const { access_token, user } = response.data;
    localStorage.setItem("token", access_token);
    localStorage.setItem("role", user.role);
    localStorage.setItem("user", JSON.stringify(user));
    if (user.role === "admin") {
      router.push("/admin/dashboard");
    } else if (user.role === "staff") {
      router.push("/staff/dashboard");
    } else {
      router.push("/trekker/dashboard");
    }
  } catch (error) {
    errorMessage.value = error.response?.data?.message || "Login failed. Please try again.";
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>

/* ===== PAGE ===== */
.login-page {
  background: #f3f6f9;
}

/* ===== HERO ===== */
.hero-section {
  min-height: 100vh;
  background:
    linear-gradient(rgba(10,25,20,.65), rgba(20,55,35,.65)),
    url("../assets/images/trekmate-hero.png");
  background-size: cover;
  background-position: center;
  display: flex;
  align-items: center;
  color: white;
}

.hero-content {
  padding: 80px 70px;
  width: 100%;
}

.brand {
  display: flex;
  align-items: center;
  gap: 20px;
}

.brand-logo {
  width: 70px;
  height: 70px;
  border-radius: 50%;
  background: rgba(255,255,255,.15);
  display: flex;
  align-items: center;
  justify-content: center;
  backdrop-filter: blur(10px);
  font-size: 34px;
  color: white;
}

.brand-title {
  color: white;
  font-size: 48px;
  font-weight: 700;
  margin: 0;
}

.brand-subtitle {
  color: rgba(255,255,255,.8);
  margin: 0;
  font-size: 17px;
}

.hero-title {
  font-size: 68px;
  font-weight: 700;
  line-height: 1.15;
  margin-top: 70px;
  color: white;
}

.hero-description {
  margin-top: 30px;
  max-width: 620px;
  color: rgba(255,255,255,.9);
  font-size: 20px;
  line-height: 1.8;
}

.hero-features {
  margin-top: 55px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.feature {
  display: flex;
  align-items: center;
  gap: 15px;
  color: white;
  font-size: 19px;
  font-weight: 500;
}

.feature i {
  color: #59d98e;
  font-size: 22px;
}

/* ===== LOGIN ===== */
.login-section {
  position: sticky;
  top: 0;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f3f6f9;
  padding: 40px;
}

.login-card {
  width: 100%;
  max-width: 440px;
  background: white;
  border-radius: 28px;
  padding: 45px;
  box-shadow: 0 30px 70px rgba(0,0,0,.15);
}

.login-icon {
  width: 90px;
  height: 90px;
  margin: auto;
  border-radius: 50%;
  background: #eaf8f0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.login-icon i {
  font-size: 52px;
  color: #198754;
}

.form-label {
  font-weight: 600;
}

.input-group-text {
  background: white;
  border-right: none;
}

.form-control {
  height: 50px;
  border-left: none;
  box-shadow: none !important;
}

.form-control:focus {
  border-color: #198754;
}

.login-btn {
  height: 52px;
  border-radius: 10px;
  font-size: 17px;
  font-weight: 600;
  transition: .3s;
}

.login-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(25,135,84,.35);
}

/* ===== ROLES ===== */
.roles-section {
  background: white;
  padding: 80px 0;
  border-top: 1px solid #e9ecef;
}

.section-badge {
  display: inline-block;
  padding: 8px 18px;
  background: #198754;
  color: #fff;
  font-size: 13px;
  font-weight: 600;
  border-radius: 30px;
  letter-spacing: .5px;
}

.role-card {
  background: #f8fffe;
  border-radius: 20px;
  padding: 40px 30px;
  text-align: center;
  cursor: pointer;
  transition: all .3s;
  border: 2px solid transparent;
  height: 100%;
}

.role-card:hover {
  transform: translateY(-8px);
  background: #198754;
  color: white;
  border-color: #198754;
  box-shadow: 0 20px 40px rgba(25,135,84,.2);
}

.role-icon {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: #e8f5ee;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 20px;
  transition: .3s;
}

.role-icon i {
  font-size: 36px;
  color: #198754;
  transition: .3s;
}

.role-card:hover .role-icon {
  background: rgba(255,255,255,.2);
}

.role-card:hover .role-icon i {
  color: white;
}

.role-card h4 {
  font-weight: 700;
  margin-bottom: 12px;
}

.role-card p {
  color: #6c757d;
  margin: 0;
  font-size: 14px;
}

.role-card:hover p {
  color: rgba(255,255,255,.85);
}

.role-link {
  margin-top: 22px;
  font-weight: 600;
  color: #198754;
  transition: .3s;
}

.role-card:hover .role-link {
  color: white;
}

/* ===== FOOTER ===== */
.site-footer {
  background: #1a1a2e;
  padding: 50px 0 30px;
  color: white;
}

.footer-logo {
  font-weight: 700;
  margin-bottom: 15px;
}

.footer-text {
  color: #b9c0ca;
  line-height: 1.8;
  font-size: 14px;
}

.footer-links {
  padding: 0;
  margin: 0;
  list-style: none;
}

.footer-links li {
  margin-bottom: 10px;
}

.footer-links a {
  color: #b9c0ca;
  text-decoration: none;
  transition: .3s;
  font-size: 14px;
}

.footer-links a:hover {
  color: #59d98e;
  padding-left: 5px;
}

.social-icons {
  display: flex;
  gap: 18px;
  font-size: 22px;
}

.social-icons i {
  cursor: pointer;
  color: #b9c0ca;
  transition: .3s;
}

.social-icons i:hover {
  color: #59d98e;
  transform: translateY(-3px);
}

.footer-hr {
  border-color: #2d3553;
  margin: 35px 0 20px;
}

.copyright {
  color: #9aa6b2;
  font-size: 14px;
}

/* ===== RESPONSIVE ===== */
@media (max-width: 992px) {
  .login-section {
    position: relative;
    height: auto;
    padding: 50px 20px;
  }
  .hero-section {
    min-height: auto;
  }
  .hero-content {
    padding: 55px 35px;
  }
  .hero-title {
    font-size: 42px;
  }
}

@media (max-width: 768px) {
  .brand {
    flex-direction: column;
    text-align: center;
  }
  .hero-title {
    font-size: 34px;
    text-align: center;
  }
  .hero-description {
    text-align: center;
    margin: 25px auto 0;
  }
  .login-card {
    padding: 30px 20px;
  }
}
</style>