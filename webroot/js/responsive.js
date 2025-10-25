/*
 * responsive.js
 * Small-screen helpers shared by the storefront and admin layouts.
 *  - wraps any table that is not already scrollable in a .table-responsive box
 *  - starts the admin sidebar collapsed on phones (the topbar button opens it)
 */
(function () {
    'use strict';

    function wrapTables(root) {
        (root || document).querySelectorAll('table').forEach(function (table) {
            if (table.closest('.table-responsive, .dataTables_wrapper, .dataTables_scroll')) {
                return;
            }
            var wrapper = document.createElement('div');
            wrapper.className = 'table-responsive';
            table.parentNode.insertBefore(wrapper, table);
            wrapper.appendChild(table);
        });
    }

    function collapseAdminSidebarOnPhones() {
        var sidebar = document.querySelector('#wrapper .sidebar');
        if (!sidebar || window.innerWidth >= 768) {
            return;
        }
        sidebar.classList.add('toggled');
        document.body.classList.add('sidebar-toggled');

        // Close the sidebar again after following a link or tapping outside it
        document.addEventListener('click', function (event) {
            if (window.innerWidth >= 768 || sidebar.classList.contains('toggled')) {
                return;
            }
            var toggle = event.target.closest('#sidebarToggleTop, #sidebarToggle');
            if (!toggle && !sidebar.contains(event.target)) {
                sidebar.classList.add('toggled');
                document.body.classList.add('sidebar-toggled');
            }
        });
    }

    function init() {
        wrapTables();
        collapseAdminSidebarOnPhones();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }
})();
