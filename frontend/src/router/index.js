import { createRouter, createWebHistory } from "vue-router";

// Import all pages
import LoginPage from "../views/LoginPage.vue";
import RegisterPage from "../views/RegisterPage.vue";

// Admin page
import AdminDashboard from "../views/admin/AdminDashboard.vue";

// Staff page
import StaffDashboard from "../views/staff/StaffDashboard.vue";

// Trekker page
import TrekkerDashboard from "../views/trekker/TrekkerDashboard.vue";

// Manage Trek page
import ManageTreks from '../views/admin/ManageTreks.vue'

// Manage Staff page
import ManageStaff from '../views/admin/ManageStaff.vue'

// Manage Users
import ManageUsers from '../views/admin/ManageUsers.vue'

// Manage Bookings
import ManageBookings from '../views/admin/ManageBookings.vue'

// Browse Treks
import BrowseTreks from '../views/trekker/BrowseTreks.vue'

// My Bookings
import MyBookings from '../views/trekker/MyBookings.vue'

// My Profile
import MyProfile from '../views/trekker/MyProfile.vue'

// here we define all application routes
const routes = [
  // Open login page by default
  {
    path: "/",
    redirect: "/login",
  },

  // Public pages
  {
    path: "/login",
    component: LoginPage,
  },
  {
    path: "/register",
    component: RegisterPage,
  },

  // Admin dashboard
  {
    path: "/admin/dashboard",
    component: AdminDashboard,
    meta: {
      requiresAuth: true,
      role: "admin",
    },
  },

  // Manage Treks
  {
  path: '/admin/treks',
  component: ManageTreks,
  meta: { requiresAuth: true, role: 'admin' }
  },

  // Manage Staff
  {
  path: '/admin/staff',
  component: ManageStaff,
  meta: { requiresAuth: true, role: 'admin' }
},

// Manage Users
{
  path: '/admin/users',
  component: ManageUsers,
  meta: { requiresAuth: true, role: 'admin' }
},

// Manage Bookings
{
  path: '/admin/bookings',
  component: ManageBookings,
  meta: { requiresAuth: true, role: 'admin' }
},

  // Staff dashboard
  {
    path: "/staff/dashboard",
    component: StaffDashboard,
    meta: {
      requiresAuth: true,
      role: "staff",
    },
  },

  // Trekker dashboard
  {
    path: "/trekker/dashboard",
    component: TrekkerDashboard,
    meta: {
      requiresAuth: true,
      role: "trekker",
    },
  },
  
  {
  path: '/trekker/browse',
  component: BrowseTreks,
  meta: { requiresAuth: true, role: 'trekker' }
},
{
  path: '/trekker/bookings',
  component: MyBookings,
  meta: { requiresAuth: true, role: 'trekker' }
},
{
  path: '/trekker/profile',
  component: MyProfile,
  meta: { requiresAuth: true, role: 'trekker' }
},

];

// Create router
const router = createRouter({
  history: createWebHistory(),
  routes,
});

// Check authentication before opening protected pages
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem("token");
  const userRole = localStorage.getItem("role");

  // Check if the page requires login
  if (to.meta.requiresAuth) {
    // User is not logged in
    if (!token) {
      next("/login");
    }
    // User role does not match
    else if (to.meta.role && to.meta.role !== userRole) {
      next("/login");
    }
    // User is allowed to access the page
    else {
      next();
    }
  } else {
    // Public page
    next();
  }
});

export default router;