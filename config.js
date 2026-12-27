// Firebase 화면의 firebaseConfig 를 여기에 붙여 넣으세요
// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
import { getAnalytics } from "firebase/analytics";
// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: "AIzaSyCrKiNj3HiA8mGJmVuP2dmMKihtd-01xDk",
  authDomain: "tokyogelato-29540.firebaseapp.com",
  projectId: "tokyogelato-29540",
  storageBucket: "tokyogelato-29540.firebasestorage.app",
  messagingSenderId: "5609111588",
  appId: "1:5609111588:web:e931a564ded745464d98b1",
  measurementId: "G-3Z1RBYJFX1"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const analytics = getAnalytics(app);
