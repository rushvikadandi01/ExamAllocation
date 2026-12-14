// Common functions and utilities for the application

// Function to show a notification
function showNotification(message, type = 'success') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} notification`;
    notification.innerHTML = message;
    
    // Append to body
    document.body.appendChild(notification);
    
    // Show notification
    setTimeout(() => {
        notification.classList.add('show');
    }, 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Add notification styling
const style = document.createElement('style');
style.textContent = `
    .notification {
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 9999;
        opacity: 0;
        transform: translateY(-10px);
        transition: all 0.3s ease;
        min-width: 250px;
        max-width: 350px;
    }
    .notification.show {
        opacity: 1;
        transform: translateY(0);
    }
`;
document.head.appendChild(style);

// Function to validate registration number
function validateRegNumber(regNumber) {
    // Basic validation - can be enhanced based on your requirements
    return regNumber && regNumber.trim().length > 0;
}

// Add confirm dialog function
function confirmAction(message, callback) {
    if (confirm(message)) {
        callback();
    }
}

// Document ready function
document.addEventListener('DOMContentLoaded', function() {
    // Add any global initialization here
    console.log('Exam Seat Allocation System initialized');
});