/**** Tailwind config ****/
/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        'sit-green': '#1F6B33',
        'sit-gold': '#D4AF37',
      }
    },
  },
  plugins: [require('@tailwindcss/forms')],
}
