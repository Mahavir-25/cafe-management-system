
         // Mobile menu toggle
        const mobileMenuButton = document.querySelector('.mobile-menu-button');
        const mobileMenu = document.querySelector('.mobile-menu');
        
        mobileMenuButton.addEventListener('click', () => {
            mobileMenu.classList.toggle('hidden');
        });
            $(document).ready(function() {
                // ✅ Common function for updating wishlist count
                function updateWishlistCount() {
                    $.ajax({
                        url: data,
                        method: "GET",
                        success: function(data) {
                            $("#wishlist-count").text(data.count);
                        }
                    });
                }
                
                // Page load pe count update
                updateWishlistCount();

                // Expose function globally, taki baaki pages bhi use kar sake
                window.updateWishlistCount = updateWishlistCount;
            });
    // Like button click
            $(".like-btn").on("click", function() {
                let productId = $(this).data("id");

                $.ajax({
                    url: "/toggle-like/" + productId + "/",
                    method: "POST",
                    data: {
                        csrfmiddlewaretoken: "{{ csrf_token }}",
                    },
                    success: function(response) {
                        if (response.liked) {
                            // visually mark as liked (red heart)
                            $("#like-icon-" + productId).addClass("text-red-600");
                        } else {
                            $("#like-icon-" + productId).removeClass("text-red-600");
                        }

                        // ✅ update wishlist count in header immediately
                        $("#wishlist-count").text(response.count);
                    }
                });
            });

    //ajax for like count closed

            $(document).on("click", ".like-btn", function () {
            let btn = $(this);
            let productId = btn.data("id");

            $.ajax({
                url: `/toggle-like/${productId}/`,
                type: "POST",
                data: {},
                headers: { "X-CSRFToken": "{{ csrf_token }}" },
                success: function (response) {
                    if (response.success) {
                        // If liked = True, show red heart
                        if (response.liked) {
                            btn.find("svg").attr("fill", "red");
                            btn.removeClass("text-gray-400").addClass("text-gray-300");
                        } 
                        // If liked = False, show gray heart
                        else {
                            btn.find("svg").attr("fill", "currentColor");
                            btn.removeClass("text-gray-300").addClass("text-gray-400");
                        }
                         // ✅ Immediately update wishlist count in header
                            if (typeof updateWishlistCount === "function") {
                                updateWishlistCount();
                            }
                    }
                }
            });
        });

    //CLOESED LIKED//
    document.addEventListener("DOMContentLoaded", function () {
        const buttons = document.querySelectorAll(".tab-button");
        const products = document.querySelectorAll(".product-card");

        buttons.forEach(button => {
            button.addEventListener("click", () => {
                // Reset active button styles
                buttons.forEach(btn => {
                    btn.classList.remove("bg-amber-600", "text-white");
                    btn.classList.add("bg-gray-200", "text-gray-700");
                });

                // Highlight clicked button
                button.classList.remove("bg-gray-200", "text-gray-700");
                button.classList.add("bg-amber-600", "text-white");

                const category = button.getAttribute("data-category");

                products.forEach(product => {
                    if (category === "all" || product.getAttribute("data-category") === category) {
                        product.style.display = "block";
                    } else {
                        product.style.display = "none";
                    }
                });
            });
        });
    });



$(document).ready(function(){

    // Open Wishlist
$("#wishlist-btn").on("click", function(){
    $("#wishlist-slider").removeClass("translate-x-full").addClass("translate-x-0");
    
    // Load wishlist items via AJAX
    $.ajax({
        url: list_url,  // Django URL that returns JSON
        method: "GET",
        success: function(data){
            let html = "";
            if(data.products.length > 0){
                data.products.forEach(function(item){
                    html += `
                      <div class="flex items-center space-x-3 border-b py-3">
                          <img src="${item.image}" class="h-14 w-14 rounded object-cover shadow" alt="${item.name}">
                          <div class="flex-1">
                              <p class="font-semibold text-amber-800">${item.name}</p>
                              <p class="text-gray-600 text-sm">${item.price}</p>
                              <a href="/product/${item.id}/" 
                                 class="inline-block mt-2 px-3 py-1 text-sm bg-amber-600 text-white rounded-lg shadow hover:bg-amber-700 transition">
                                 View Product
                              </a>
                          </div>
                      </div>
                    `;
                });
            } else {
                html = `<p class="text-gray-500 text-center py-10">No wishlist product</p>`;
            }
            $("#wishlist-content").html(html);
        }
    });
});

// Close Wishlist
$("#close-wishlist").on("click", function(){
    $("#wishlist-slider").removeClass("translate-x-0").addClass("translate-x-full");
});


});