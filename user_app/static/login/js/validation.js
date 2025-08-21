document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("signupForm").addEventListener("submit", function (event) {
        // Prevent form submission
        event.preventDefault();

        // Clear previous error messages
        clearErrors();

        // Validation flags
        let isValid = true;

        // Get input field values
        const fname = document.getElementById("fname").value.trim();
        const email = document.getElementById("email").value.trim();
        const password = document.getElementById("pswd").value;
        const confirmPassword = document.getElementById("rpswd").value;

        // Validate first name
        if (fname === "") {
            setError("fnameError", "First name is required");
            isValid = false;
        }

        if (email === "") {
            setError("emailError", "Email is required");
            isValid = false;
        } else if (!isValidEmail(email)) {
            setError("emailError", "Enter a valid email address");
            isValid = false;
        }

        // Validate password
        if (password === "") {
            setError("passwordError", "Password is required");
            isValid = false;
        } else if (password.length < 6) {
            setError("passwordError", "Password must be at least 6 characters");
            isValid = false;
        }

        // Validate confirm password
        if (confirmPassword !== password) {
            setError("confirmPasswordError", "Passwords do not match");
            isValid = false;
        }

        // If all validations pass
        if (isValid) {
            alert("Form submitted successfully!");
        }
    });

    function setError(elementId, message) {
        document.getElementById(elementId).innerText = message;
    }

    function clearErrors() {
        document.querySelectorAll(".error").forEach((errorSpan) => (errorSpan.innerText = ""));
    }

    function isValidEmail(email) {
        const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailPattern.test(email);
    }
});
