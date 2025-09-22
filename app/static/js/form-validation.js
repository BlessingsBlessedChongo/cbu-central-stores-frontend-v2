$(document).ready(function() {
    $('#deliveryForm, #damageReportForm').each(function() {
        $(this).validate({
            rules: {
                stock_id: {
                    required: true
                },
                quantity: {
                    required: true,
                    number: true,
                    min: 1
                },
                quantity_damaged: {
                    required: true,
                    number: true,
                    min: 1
                },
                destination: {
                    required: true,
                    minlength: 2,
                    maxlength: 100
                },
                description: {
                    required: true,
                    minlength: 10,
                    maxlength: 1000
                },
                delivery_date: {
                    required: true,
                    date: true
                },
                reported_date: {
                    required: true,
                    date: true
                },
                notes: {
                    maxlength: 500
                }
            },
            messages: {
                stock_id: "Please select a stock item",
                quantity: {
                    required: "Please enter a quantity",
                    number: "Quantity must be a number",
                    min: "Quantity must be at least 1"
                },
                quantity_damaged: {
                    required: "Please enter the damaged quantity",
                    number: "Quantity must be a number",
                    min: "Quantity must be at least 1"
                },
                destination: {
                    required: "Please enter a destination",
                    minlength: "Destination must be at least 2 characters",
                    maxlength: "Destination cannot exceed 100 characters"
                },
                description: {
                    required: "Please provide a description",
                    minlength: "Description must be at least 10 characters",
                    maxlength: "Description cannot exceed 1000 characters"
                },
                delivery_date: "Please select a valid delivery date",
                reported_date: "Please select a valid reported date",
                notes: "Notes cannot exceed 500 characters"
            },
            errorElement: 'span',
            errorClass: 'invalid-feedback',
            highlight: function(element) {
                $(element).addClass('is-invalid');
            },
            unhighlight: function(element) {
                $(element).removeClass('is-invalid');
            },
            errorPlacement: function(error, element) {
                error.insertAfter(element);
            }
        });
    });
});