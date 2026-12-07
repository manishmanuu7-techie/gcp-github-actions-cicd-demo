
/* =====================================
   CLOUDMART - JAVASCRIPT
   ===================================== */

document.addEventListener("DOMContentLoaded", () => {

    const searchInput = document.getElementById("searchInput");
    const productGrid = document.getElementById("productGrid");
    const categoryButtons = document.querySelectorAll(".category-button");
    const cartCount = document.getElementById("cartCount");
    const cartButton = document.getElementById("cartButton");
    const emptyMessage = document.getElementById("emptyMessage");

    let selectedCategory = "all";

    // Search and category filtering
    function filterProducts() {

        const searchText = searchInput.value.toLowerCase().trim();

        const products = productGrid.querySelectorAll(".product-card");

        let visibleCount = 0;

        products.forEach(product => {

            const productName = product.dataset.name;
            const productCategory = product.dataset.category;

            const matchesSearch = productName.includes(searchText);

            const matchesCategory =
                selectedCategory === "all" ||
                productCategory === selectedCategory;

            const shouldDisplay = matchesSearch && matchesCategory;

            product.style.display = shouldDisplay ? "" : "none";

            if (shouldDisplay) {
                visibleCount++;
            }

        });

        emptyMessage.hidden = visibleCount !== 0;
    }

    // Search event
    searchInput.addEventListener("input", filterProducts);

    // Category filtering
    categoryButtons.forEach(button => {

        button.addEventListener("click", () => {

            categoryButtons.forEach(btn => {
                btn.classList.remove("active");
            });

            button.classList.add("active");

            selectedCategory = button.dataset.category;

            filterProducts();

        });

    });

    // Add product to shopping cart
    productGrid.addEventListener("click", async event => {

        const button = event.target.closest(".add-button");

        if (!button) return;

        const productId = button.dataset.productId;

        button.disabled = true;
        button.textContent = "Adding...";

        try {

            const response = await fetch("/api/cart/add", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    product_id: Number(productId)
                })

            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || "Unable to add product");
            }

            cartCount.textContent = result.cart_count;

            button.textContent = "Added ✓";

            setTimeout(() => {
                button.textContent = "Add to cart";
            }, 1200);

        } catch (error) {

            console.error("Cart error:", error);

            button.textContent = "Try again";

            alert(error.message || "Something went wrong.");

        } finally {

            button.disabled = false;

        }

    });

    // Open shopping cart
    cartButton.addEventListener("click", () => {
        window.location.href = "/cart";
    });

});
