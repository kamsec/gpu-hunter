/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/**/*.{ts,tsx}',
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        primary: 'black',
        secondary: '#888e99'
      },
      screens: {
        '3xl': '1600px',
        // fix mobile hover issue - https://github.com/tailwindlabs/tailwindcss/discussions/1739
        'betterhover': {'raw': '(hover: hover)'},
      },
    },
  },
  plugins: [],
}
