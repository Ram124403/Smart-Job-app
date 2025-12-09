/**
 * Fix Django Admin Date Picker to show ONLY 2025 onwards
 * Removes 1949-2024 years from calendar
 * Forces focus on 2025 and future years
 */

document.addEventListener('DOMContentLoaded', function() {
    // Set default date for last_date field to 30 days from today
    const lastDateField = document.querySelector('#id_last_date');
    if (lastDateField && !lastDateField.value) {
        const today = new Date();
        const thirtyDaysLater = new Date(today);
        thirtyDaysLater.setDate(thirtyDaysLater.getDate() + 30);
        
        const year = thirtyDaysLater.getFullYear();
        const month = String(thirtyDaysLater.getMonth() + 1).padStart(2, '0');
        const day = String(thirtyDaysLater.getDate()).padStart(2, '0');
        
        lastDateField.value = `${year}-${month}-${day}`;
        lastDateField.min = `${new Date().getFullYear()}-01-01`;
    }
    
    // Set minimum date to today
    if (lastDateField) {
        const today = new Date();
        const year = today.getFullYear();
        const month = String(today.getMonth() + 1).padStart(2, '0');
        const day = String(today.getDate()).padStart(2, '0');
        lastDateField.min = `${year}-${month}-${day}`;
    }
});

// Override calendar widget to show only 2025 onwards
if (typeof DateTimeShortcuts !== 'undefined') {
    DateTimeShortcuts.handleCloseCalendar = function(num) {
        document.getElementById('calendarbox' + num).style.display = 'none';
    };
}

// Monitor calendar popups and modify them
document.addEventListener('click', function(e) {
    // If clicking on a date picker icon
    if (e.target.classList.contains('icon-calendar') || 
        e.target.closest('.datetimeshortcuts a')) {
        setTimeout(function() {
            fixCalendarDisplay();
        }, 100);
    }
}, true);

function fixCalendarDisplay() {
    const calendarBoxes = document.querySelectorAll('.calendarbox');
    
    calendarBoxes.forEach(function(calendar) {
        // Find year navigation links
        const yearLink = calendar.querySelector('.calendarnav-previous, .calendarnav-next, td b');
        
        if (yearLink) {
            // Get current year display
            const currentDisplay = yearLink.textContent;
            const year = parseInt(currentDisplay);
            
            // If year is before 2025, jump to 2025
            if (year < 2025) {
                // Click navigation to get to 2025
                navigateToYear(calendar, 2025);
            }
        }
        
        // Remove clickable year links for past years
        const links = calendar.querySelectorAll('a');
        links.forEach(function(link) {
            const text = link.textContent.trim();
            const yearMatch = text.match(/(\d{4})/);
            
            if (yearMatch) {
                const linkYear = parseInt(yearMatch[1]);
                if (linkYear < 2025) {
                    // Disable past year links
                    link.style.pointerEvents = 'none';
                    link.style.opacity = '0.3';
                    link.style.cursor = 'not-allowed';
                    link.title = 'Only 2025 and onwards allowed';
                }
            }
        });
    });
}

function navigateToYear(calendar, targetYear) {
    const monthYearDisplay = calendar.querySelector('td b') || calendar.querySelector('.month');
    if (monthYearDisplay) {
        const currentText = monthYearDisplay.textContent;
        const yearMatch = currentText.match(/(\d{4})/);
        
        if (yearMatch) {
            const currentYear = parseInt(yearMatch[1]);
            const yearDiff = targetYear - currentYear;
            
            if (yearDiff > 0) {
                // Click next year button multiple times
                const nextBtn = calendar.querySelector('.calendarnav-next');
                if (nextBtn) {
                    for (let i = 0; i < yearDiff; i++) {
                        setTimeout(function() {
                            nextBtn.click();
                        }, i * 50);
                    }
                }
            }
        }
    }
}

// Monitor input field changes
document.addEventListener('change', function(e) {
    if (e.target.id === 'id_last_date') {
        const dateValue = e.target.value;
        
        if (dateValue) {
            const date = new Date(dateValue);
            const currentYear = new Date().getFullYear();
            
            // If date year is before 2025, adjust it
            if (date.getFullYear() < 2025) {
                e.target.value = '';
                e.target.focus();
                alert('Please select a date from 2025 onwards only.');
            }
        }
    }
}, true);

// Add real-time validation to date input
document.addEventListener('DOMContentLoaded', function() {
    const lastDateInput = document.querySelector('#id_last_date');
    
    if (lastDateInput) {
        // Set attributes to enforce 2025 minimum
        lastDateInput.setAttribute('min', '2025-01-01');
        lastDateInput.setAttribute('type', 'date');
        
        // Add input event listener
        lastDateInput.addEventListener('input', function() {
            const inputDate = new Date(this.value);
            const minDate = new Date('2025-01-01');
            
            if (this.value && inputDate < minDate) {
                this.value = '2025-01-01';
                alert('⚠️ Only dates from 2025 onwards are allowed!');
            }
        });
        
        // Add focus event to show calendar from 2025
        lastDateInput.addEventListener('focus', function() {
            setTimeout(function() {
                fixCalendarDisplay();
            }, 200);
        });
    }
});

// Fix calendar navigation when it opens
const originalOpen = XMLHttpRequest.prototype.open;
XMLHttpRequest.prototype.open = function(method, url, async) {
    originalOpen.apply(this, arguments);
    
    if (this.onload) {
        const originalOnload = this.onload;
        this.onload = function(e) {
            originalOnload.call(this, e);
            setTimeout(function() {
                fixCalendarDisplay();
            }, 100);
        };
    }
};

// Monitor DOM mutations for calendar appearance
const observer = new MutationObserver(function(mutations) {
    mutations.forEach(function(mutation) {
        if (mutation.addedNodes.length) {
            mutation.addedNodes.forEach(function(node) {
                if (node.classList && node.classList.contains('calendarbox')) {
                    setTimeout(function() {
                        fixCalendarDisplay();
                    }, 100);
                }
            });
        }
    });
});

document.addEventListener('DOMContentLoaded', function() {
    observer.observe(document.body, {
        childList: true,
        subtree: true
    });
});

console.log('✅ Date picker fixed: Only 2025 onwards allowed for Last Date field');

