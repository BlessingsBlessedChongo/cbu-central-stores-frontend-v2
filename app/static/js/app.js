// CBU Central Stores - Main JavaScript File

class App {
    constructor() {
        this.init();
    }
    
    init() {
        this.setupEventListeners();
        this.setupDataTables();
        this.setupFormValidation();
        this.setupAutoSave();
    }
    
    setupEventListeners() {
        // Auto-submit forms on change
        document.querySelectorAll('form[data-auto-submit]').forEach(form => {
            form.addEventListener('change', () => {
                form.submit();
            });
        });
        
        // Confirm destructive actions
        document.querySelectorAll('[data-confirm]').forEach(element => {
            element.addEventListener('click', (e) => {
                const message = element.getAttribute('data-confirm') || 'Are you sure?';
                if (!confirm(message)) {
                    e.preventDefault();
                }
            });
        });
        
        // Auto-dismiss alerts
        document.querySelectorAll('.alert-auto-dismiss').forEach(alert => {
            setTimeout(() => {
                bootstrap.Alert.getOrCreateInstance(alert).close();
            }, 5000);
        });
    }
    
    setupDataTables() {
        // Initialize DataTables with common settings
        document.querySelectorAll('table[data-datatable]').forEach(table => {
            $(table).DataTable({
                responsive: true,
                pageLength: 25,
                order: [],
                language: {
                    search: "_INPUT_",
                    searchPlaceholder: "Search...",
                    lengthMenu: "_MENU_ records per page",
                    info: "Showing _START_ to _END_ of _TOTAL_ entries",
                    infoEmpty: "Showing 0 to 0 of 0 entries",
                    infoFiltered: "(filtered from _MAX_ total entries)"
                }
            });
        });
    }
    
    setupFormValidation() {
        // Add Bootstrap validation styles
        const forms = document.querySelectorAll('.needs-validation');
        forms.forEach(form => {
            form.addEventListener('submit', (event) => {
                if (!form.checkValidity()) {
                    event.preventDefault();
                    event.stopPropagation();
                }
                form.classList.add('was-validated');
            });
        });
    }
    
    setupAutoSave() {
        // Auto-save form data
        document.querySelectorAll('form[data-auto-save]').forEach(form => {
            const saveKey = form.getAttribute('data-auto-save') || 'autoSave';
            
            // Load saved data
            const savedData = localStorage.getItem(saveKey);
            if (savedData) {
                try {
                    const data = JSON.parse(savedData);
                    this.populateForm(form, data);
                } catch (e) {
                    console.warn('Failed to load auto-save data:', e);
                }
            }
            
            // Save on input
            form.addEventListener('input', this.debounce(() => {
                const formData = this.serializeForm(form);
                localStorage.setItem(saveKey, JSON.stringify(formData));
            }, 500));
            
            // Clear on submit
            form.addEventListener('submit', () => {
                localStorage.removeItem(saveKey);
            });
        });
    }
    
    serializeForm(form) {
        const formData = new FormData(form);
        const data = {};
        for (let [key, value] of formData.entries()) {
            data[key] = value;
        }
        return data;
    }
    
    populateForm(form, data) {
        Object.keys(data).forEach(key => {
            const element = form.querySelector(`[name="${key}"]`);
            if (element) {
                element.value = data[key];
            }
        });
    }
    
    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
    
    // Utility methods
    showLoading() {
        document.getElementById('loadingSpinner').style.display = 'flex';
    }
    
    hideLoading() {
        document.getElementById('loadingSpinner').style.display = 'none';
    }
    
    showToast(message, type = 'info') {
        const toastContainer = document.getElementById('toastContainer') || this.createToastContainer();
        const toast = this.createToast(message, type);
        toastContainer.appendChild(toast);
        bootstrap.Toast.getOrCreateInstance(toast).show();
    }
    
    createToastContainer() {
        const container = document.createElement('div');
        container.id = 'toastContainer';
        container.className = 'position-fixed top-0 end-0 p-3';
        container.style.zIndex = '9999';
        document.body.appendChild(container);
        return container;
    }
    
    createToast(message, type) {
        const toast = document.createElement('div');
        toast.className = `toast align-items-center text-bg-${type} border-0`;
        toast.innerHTML = `
            <div class="d-flex">
                <div class="toast-body">${message}</div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        `;
        
        toast.addEventListener('hidden.bs.toast', () => {
            toast.remove();
        });
        
        return toast;
    }
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.app = new App();
});

// Export for global access
window.App = App;