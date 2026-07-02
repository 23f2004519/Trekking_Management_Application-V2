import { createApp } from "vue";
import App from "./App.vue";
import router from "./router/index.js";

// Create Vue application
const app = createApp(App);

// Add router to the application
app.use(router);

// Start the application
app.mount("#app");