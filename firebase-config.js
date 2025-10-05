// Firebase configuration for ExoClassify
import { initializeApp } from "firebase/app";
import { getAnalytics } from "firebase/analytics";

const firebaseConfig = {
  apiKey: "AIzaSyAUhWXb9C1huzUqLQQ6T26oqIYWto8P1NA",
  authDomain: "exoplanet-7c6d6.firebaseapp.com",
  projectId: "exoplanet-7c6d6",
  storageBucket: "exoplanet-7c6d6.firebasestorage.app",
  messagingSenderId: "864841469417",
  appId: "1:864841469417:web:8b4ea7af86c61a3ccc4f78",
  measurementId: "G-CBS87G7MW6"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const analytics = getAnalytics(app);

export { app, analytics };