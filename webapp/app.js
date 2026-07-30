const telegramWebApp = window.Telegram?.WebApp;

if (telegramWebApp) {
    telegramWebApp.ready();
    telegramWebApp.expand();

    telegramWebApp.setHeaderColor?.("#050505");
    telegramWebApp.setBackgroundColor?.("#050505");
}

const menuNavigationButton = document.getElementById(
    "menu-navigation-button",
);

const ordersNavigationButton = document.getElementById(
    "orders-navigation-button",
);

const profileNavigationButton = document.getElementById(
    "profile-navigation-button",
);

const profileWarning = document.getElementById(
    "profile-warning",
);

const menuPage = document.getElementById("menu-page");

const ordersPage = document.getElementById(
    "orders-page",
);

const profilePage = document.getElementById(
    "profile-page",
);

const ordersLoading = document.getElementById(
    "orders-loading",
);

const ordersEmpty = document.getElementById(
    "orders-empty",
);

const ordersList = document.getElementById(
    "orders-list",
);

const refreshOrdersButton = document.getElementById(
    "refresh-orders-button",
);

const orderDetailsOverlay = document.getElementById(
    "order-details-overlay",
);

const closeOrderDetailsButton = document.getElementById(
    "close-order-details-button",
);

const orderDetailsTitle = document.getElementById(
    "order-details-title",
);

const orderDetailsLoading = document.getElementById(
    "order-details-loading",
);

const orderDetailsContent = document.getElementById(
    "order-details-content",
);

const orderDetailsStatus = document.getElementById(
    "order-details-status",
);

const orderDetailsDate = document.getElementById(
    "order-details-date",
);

const orderDetailsItems = document.getElementById(
    "order-details-items",
);

const orderDetailsCommentBlock = document.getElementById(
    "order-details-comment-block",
);

const orderDetailsComment = document.getElementById(
    "order-details-comment",
);

const orderDetailsAddressBlock = document.getElementById(
    "order-details-address-block",
);

const orderDetailsAddress = document.getElementById(
    "order-details-address",
);

const orderDetailsTotal = document.getElementById(
    "order-details-total",
);

const categoriesContainer = document.getElementById("categories");
const dishesContainer = document.getElementById("dishes");
const dishesTitle = document.getElementById("dishes-title");
const statusElement = document.getElementById("status");

const profileLoading = document.getElementById(
    "profile-loading",
);

const profileContent = document.getElementById(
    "profile-content",
);

const profileSummary = document.getElementById(
    "profile-summary",
);

const profileSummaryName = document.getElementById(
    "profile-summary-name",
);

const profileSummaryPhone = document.getElementById(
    "profile-summary-phone",
);

const profileSummaryAddress = document.getElementById(
    "profile-summary-address",
);

const profileSummaryComment = document.getElementById(
    "profile-summary-comment",
);

const profileSummaryCommentRow = document.getElementById(
    "profile-summary-comment-row",
);

const editProfileButton = document.getElementById(
    "edit-profile-button",
);

const profileForm = document.getElementById(
    "profile-form",
);

const profileNameInput = document.getElementById(
    "profile-name",
);

const profilePhoneInput = document.getElementById(
    "profile-phone",
);

const profileAddressInput = document.getElementById(
    "profile-address",
);

const profileAddressCommentInput = document.getElementById(
    "profile-address-comment",
);

const saveProfileButton = document.getElementById(
    "save-profile-button",
);

const cartBar = document.getElementById("cart-bar");
const cartSummary = document.getElementById("cart-summary");
const openCartButton = document.getElementById("open-cart-button");

const cartOverlay = document.getElementById("cart-overlay");
const cartItemsContainer = document.getElementById("cart-items");
const cartTotalPrice = document.getElementById("cart-total-price");

const closeCartButton = document.getElementById("close-cart-button");
const checkoutButton = document.getElementById("checkout-button");
const clearCartButton = document.getElementById("clear-cart-button");

const successOverlay = document.getElementById("success-overlay");

const successOrderNumber = document.getElementById(
    "success-order-number",
);

const successOrderTotal = document.getElementById(
    "success-order-total",
);

const successCloseButton = document.getElementById(
    "success-close-button",
);

let categories = [];
let dishes = [];
let activeCategoryId = null;

let cartData = {
    items: [],
    total_quantity: 0,
    total_price: 0,
};

let profileData = {
    telegram_id: null,
    delivery_name: "",
    phone: "",
    address: "",
    address_comment: "",
    is_complete: false,
};

let ordersData = [];
let ordersLoaded = false;
let ordersRequestInProgress = false;

let requestInProgress = false;
let profileRequestInProgress = false;


function getTelegramId() {
    const telegramId =
        telegramWebApp?.initDataUnsafe?.user?.id;

    if (telegramId) {
        return Number(telegramId);
    }

    const queryParameters = new URLSearchParams(
        window.location.search,
    );

    const testTelegramId = queryParameters.get("telegram_id");

    if (testTelegramId) {
        return Number(testTelegramId);
    }

    return null;
}


const telegramId = getTelegramId();


async function requestJson(url, options = {}) {
    const response = await fetch(url, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...options.headers,
        },
    });

    let payload = null;

    try {
        payload = await response.json();
    } catch {
        payload = null;
    }

    if (!response.ok) {
        const detail = payload?.detail;

        let message = `Ошибка запроса: ${response.status}`;

        if (typeof detail === "string") {
            message = detail;
        } else if (Array.isArray(detail)) {
            message = detail
                .map((item) => item.msg)
                .join("\n");
        }

        const error = new Error(message);

        error.status = response.status;
        error.payload = payload;

        throw error;
    }

    return payload;
}


function showMessage(message) {
    if (telegramWebApp?.showAlert) {
        try {
            telegramWebApp.showAlert(message);
            return;
        } catch {
            // Telegram popup недоступен.
        }
    }

    alert(message);
}


function showStatus(message) {
    statusElement.textContent = message;
    statusElement.classList.remove("status-hidden");
}


function hideStatus() {
    statusElement.classList.add("status-hidden");
}


function formatPrice(price) {
    return `${Number(price).toLocaleString("ru-RU")} ₫`;
}


function scrollToProfileContent() {
    window.requestAnimationFrame(() => {
        const target = profileData.is_complete
            ? profileSummary
            : profileForm;

        target.scrollIntoView({
            behavior: "smooth",
            block: "start",
        });
    });
}


function setActivePage(pageName) {
    const isMenuPage = pageName === "menu";
    const isOrdersPage = pageName === "orders";
    const isProfilePage = pageName === "profile";

    menuPage.classList.toggle(
        "page-hidden",
        !isMenuPage,
    );

    ordersPage.classList.toggle(
        "page-hidden",
        !isOrdersPage,
    );

    profilePage.classList.toggle(
        "page-hidden",
        !isProfilePage,
    );

    menuNavigationButton.classList.toggle(
        "navigation-button-active",
        isMenuPage,
    );

    ordersNavigationButton.classList.toggle(
        "navigation-button-active",
        isOrdersPage,
    );

    profileNavigationButton.classList.toggle(
        "navigation-button-active",
        isProfilePage,
    );

    renderCartBar();

    if (isOrdersPage) {
        loadOrders();

        window.scrollTo({
            top: 0,
            behavior: "smooth",
        });

        return;
    }

    if (isProfilePage) {
        scrollToProfileContent();
        return;
    }

    window.scrollTo({
        top: 0,
        behavior: "smooth",
    });
}

function updateProfileWarning() {
    profileWarning.classList.toggle(
        "profile-warning-hidden",
        profileData.is_complete,
    );
}


function fillProfileForm() {
    const telegramFirstName =
        telegramWebApp?.initDataUnsafe?.user?.first_name || "";

    profileNameInput.value =
        profileData.delivery_name ||
        telegramFirstName;

    profilePhoneInput.value =
        profileData.phone || "";

    profileAddressInput.value =
        profileData.address || "";

    profileAddressCommentInput.value =
        profileData.address_comment || "";
}


function renderProfileSummary() {
    if (!profileData.is_complete) {
        profileSummary.classList.add(
            "profile-summary-hidden",
        );

        profileForm.classList.remove(
            "profile-form-hidden",
        );

        return;
    }

    profileSummaryName.textContent =
        profileData.delivery_name;

    profileSummaryPhone.textContent =
        profileData.phone;

    profileSummaryAddress.textContent =
        profileData.address;

    const hasComment = Boolean(
        profileData.address_comment,
    );

    profileSummaryCommentRow.classList.toggle(
        "profile-summary-hidden",
        !hasComment,
    );

    profileSummaryComment.textContent =
        profileData.address_comment || "—";

    profileSummary.classList.remove(
        "profile-summary-hidden",
    );

    profileForm.classList.add(
        "profile-form-hidden",
    );
}


function renderProfile() {
    fillProfileForm();
    renderProfileSummary();
    updateProfileWarning();

    profileLoading.classList.add("status-hidden");

    profileContent.classList.remove(
        "profile-content-hidden",
    );
}


async function loadProfile() {
    if (!telegramId) {
        renderProfile();
        return;
    }

    try {
        profileData = await requestJson(
            `/profile?telegram_id=${telegramId}`,
        );
    } catch (error) {
        console.error(error);

        profileData = {
            telegram_id: telegramId,
            delivery_name: "",
            phone: "",
            address: "",
            address_comment: "",
            is_complete: false,
        };
    }

    renderProfile();
}


async function saveProfile(event) {
    event.preventDefault();

    if (!telegramId) {
        showMessage("Telegram ID не найден.");
        return;
    }

    if (profileRequestInProgress) {
        return;
    }

    const deliveryName =
        profileNameInput.value.trim();

    const phone =
        profilePhoneInput.value.trim();

    const address =
        profileAddressInput.value.trim();

    const addressComment =
        profileAddressCommentInput.value.trim();

    if (deliveryName.length < 2) {
        showMessage("Укажите имя получателя.");
        profileNameInput.focus();
        return;
    }

    if (phone.length < 6) {
        showMessage("Укажите номер телефона.");
        profilePhoneInput.focus();
        return;
    }

    if (address.length < 5) {
        showMessage("Укажите адрес доставки.");
        profileAddressInput.focus();
        return;
    }

    profileRequestInProgress = true;

    saveProfileButton.disabled = true;
    saveProfileButton.textContent =
        "Сохраняем профиль...";

    try {
        profileData = await requestJson(
            "/profile",
            {
                method: "PUT",
                body: JSON.stringify({
                    telegram_id: telegramId,
                    delivery_name: deliveryName,
                    phone,
                    address,
                    address_comment:
                        addressComment || null,
                }),
            },
        );

        renderProfile();

        profileSummary.scrollIntoView({
            behavior: "smooth",
            block: "start",
        });

        showMessage("Профиль сохранён.");
    } catch (error) {
        console.error(error);
        showMessage(error.message);
    } finally {
        profileRequestInProgress = false;

        saveProfileButton.disabled = false;
        saveProfileButton.textContent =
            "Сохранить профиль";
    }
}


function createDishImage(
    dish,
    className = "dish-image",
) {
    if (!dish.photo) {
        const placeholder = document.createElement("div");

        placeholder.className = className;
        placeholder.textContent = "🍽️";

        return placeholder;
    }

    const image = document.createElement("img");

    image.className = className;
    image.src = `/dish-images/${dish.id ?? dish.dish_id}`;
    image.alt = dish.name;
    image.loading = "lazy";

    image.addEventListener("error", () => {
        const placeholder = document.createElement("div");

        placeholder.className = className;
        placeholder.textContent = "🍽️";

        image.replaceWith(placeholder);
    });

    return image;
}


function getDishQuantity(dishId) {
    const item = cartData.items.find(
        (cartItem) => cartItem.dish_id === dishId,
    );

    return item?.quantity ?? 0;
}


function renderCategories() {
    categoriesContainer.innerHTML = "";

    categories.forEach((category) => {
        const button = document.createElement("button");

        button.type = "button";
        button.className = "category-button";

        if (category.id === activeCategoryId) {
            button.classList.add(
                "category-button-active",
            );
        }

        const emoji = document.createElement("span");

        emoji.className = "category-emoji";
        emoji.textContent = category.emoji || "🍽️";

        const name = document.createElement("span");

        name.className = "category-name";
        name.textContent = category.name;

        button.append(emoji, name);

        button.addEventListener("click", async () => {
            await selectCategory(category);
        });

        categoriesContainer.appendChild(button);
    });
}


async function updateCart(action, dishId) {
    if (!telegramId || requestInProgress) {
        return;
    }

    requestInProgress = true;

    try {
        cartData = await requestJson(
            `/cart/${action}`,
            {
                method: "POST",
                body: JSON.stringify({
                    telegram_id: telegramId,
                    dish_id: dishId,
                }),
            },
        );

        renderDishes();
        renderCartBar();
        renderCartItems();
    } catch (error) {
        console.error(error);
        showMessage(error.message);
    } finally {
        requestInProgress = false;
    }
}


function createDishActions(dish) {
    const actions = document.createElement("div");

    actions.className = "dish-actions";

    const quantity = getDishQuantity(dish.id);

    if (quantity === 0) {
        const button = document.createElement("button");

        button.type = "button";
        button.className = "add-button";
        button.textContent = "Добавить";

        button.addEventListener("click", async () => {
            await updateCart("add", dish.id);
        });

        actions.appendChild(button);

        return actions;
    }

    const control = document.createElement("div");

    control.className = "quantity-control";

    const minusButton = document.createElement("button");

    minusButton.type = "button";
    minusButton.className = "quantity-button";
    minusButton.textContent = "−";

    minusButton.addEventListener("click", async () => {
        await updateCart("remove", dish.id);
    });

    const quantityElement = document.createElement("span");

    quantityElement.className = "quantity-value";
    quantityElement.textContent = String(quantity);

    const plusButton = document.createElement("button");

    plusButton.type = "button";
    plusButton.className = "quantity-button";
    plusButton.textContent = "+";

    plusButton.addEventListener("click", async () => {
        await updateCart("add", dish.id);
    });

    control.append(
        minusButton,
        quantityElement,
        plusButton,
    );

    actions.appendChild(control);

    return actions;
}


function renderDishes() {
    dishesContainer.innerHTML = "";

    if (dishes.length === 0) {
        showStatus("В этой категории пока нет блюд.");
        return;
    }

    hideStatus();

    dishes.forEach((dish) => {
        const card = document.createElement("article");

        card.className = "dish-card";

        const image = createDishImage(dish);

        const content = document.createElement("div");
        content.className = "dish-content";

        const top = document.createElement("div");
        top.className = "dish-top";

        const name = document.createElement("h3");
        name.className = "dish-name";
        name.textContent = dish.name;

        const price = document.createElement("p");
        price.className = "dish-price";
        price.textContent = formatPrice(dish.price);

        const description = document.createElement("p");

        description.className = "dish-description";
        description.textContent =
            dish.description ||
            "Описание пока не добавлено.";

        top.append(name, price);

        content.append(
            top,
            description,
            createDishActions(dish),
        );

        card.append(image, content);

        dishesContainer.appendChild(card);
    });
}


function renderCartBar() {
    if (cartData.total_quantity === 0) {
        cartBar.classList.add("cart-bar-hidden");
        return;
    }

    cartSummary.textContent =
        `${cartData.total_quantity} шт. · ` +
        formatPrice(cartData.total_price);

    cartBar.classList.remove("cart-bar-hidden");
}


function createCartItem(cartItem) {
    const item = document.createElement("article");

    item.className = "cart-item";

    const image = createDishImage(
        cartItem,
        "cart-item-image",
    );

    const information = document.createElement("div");

    const name = document.createElement("p");

    name.className = "cart-item-name";
    name.textContent = cartItem.name;

    const price = document.createElement("p");

    price.className = "cart-item-price";
    price.textContent = formatPrice(
        cartItem.total_price,
    );

    information.append(name, price);

    const controls = document.createElement("div");

    controls.className = "cart-item-controls";

    const minusButton = document.createElement("button");

    minusButton.type = "button";
    minusButton.className = "cart-small-button";
    minusButton.textContent = "−";

    minusButton.addEventListener("click", async () => {
        await updateCart(
            "remove",
            cartItem.dish_id,
        );
    });

    const quantityElement = document.createElement("span");

    quantityElement.className = "cart-item-quantity";
    quantityElement.textContent = String(
        cartItem.quantity,
    );

    const plusButton = document.createElement("button");

    plusButton.type = "button";
    plusButton.className = "cart-small-button";
    plusButton.textContent = "+";

    plusButton.addEventListener("click", async () => {
        await updateCart(
            "add",
            cartItem.dish_id,
        );
    });

    controls.append(
        minusButton,
        quantityElement,
        plusButton,
    );

    item.append(
        image,
        information,
        controls,
    );

    return item;
}


function renderCartItems() {
    cartItemsContainer.innerHTML = "";

    cartTotalPrice.textContent = formatPrice(
        cartData.total_price,
    );

    if (cartData.total_quantity === 0) {
        const empty = document.createElement("div");

        empty.className = "cart-empty";
        empty.textContent = "Корзина пока пустая.";

        cartItemsContainer.appendChild(empty);

        checkoutButton.disabled = true;

        return;
    }

    checkoutButton.disabled = false;

    cartData.items.forEach((cartItem) => {
        cartItemsContainer.appendChild(
            createCartItem(cartItem),
        );
    });
}


async function loadCart() {
    if (!telegramId) {
        return;
    }

    try {
        cartData = await requestJson(
            `/cart?telegram_id=${telegramId}`,
        );

        renderCartBar();
        renderCartItems();
        renderDishes();
    } catch (error) {
        console.error(error);
        showMessage(error.message);
    }
}


function openCart() {
    renderCartItems();

    cartOverlay.classList.remove(
        "cart-overlay-hidden",
    );

    document.body.classList.add("modal-open");
}


function closeCart() {
    cartOverlay.classList.add(
        "cart-overlay-hidden",
    );

    document.body.classList.remove("modal-open");
}


function openSuccessScreen(order) {
    successOrderNumber.textContent =
        `Заказ №${order.id}`;

    successOrderTotal.textContent = formatPrice(
        order.total_amount,
    );

    successOverlay.classList.remove(
        "success-overlay-hidden",
    );

    document.body.classList.add("modal-open");
}


function closeSuccessScreen() {
    successOverlay.classList.add(
        "success-overlay-hidden",
    );

    document.body.classList.remove("modal-open");

    setActivePage("menu");
}


async function clearCart() {
    if (!telegramId) {
        return;
    }

    try {
        cartData = await requestJson(
            `/cart?telegram_id=${telegramId}`,
            {
                method: "DELETE",
            },
        );

        renderDishes();
        renderCartBar();
        renderCartItems();

        closeCart();
    } catch (error) {
        console.error(error);
        showMessage(error.message);
    }
}


async function selectCategory(category) {
    activeCategoryId = category.id;

    renderCategories();

    dishesTitle.textContent = category.name;
    dishesContainer.innerHTML = "";

    showStatus("Загружаем блюда...");

    try {
        dishes = await requestJson(
            `/dishes/${category.id}/`,
        );

        renderDishes();
    } catch (error) {
        console.error(error);
        showStatus("Не удалось загрузить блюда.");
    }
}


async function checkout() {
    if (!telegramId) {
        showMessage("Telegram ID не найден.");
        return;
    }

    if (cartData.total_quantity === 0) {
        showMessage("Корзина пуста.");
        return;
    }

    try {
        profileData = await requestJson(
            `/profile?telegram_id=${telegramId}`,
        );

        renderProfile();
    } catch (error) {
        console.error(error);
        profileData.is_complete = false;
    }

    if (!profileData.is_complete) {
        closeCart();
        setActivePage("profile");

        showMessage(
            "Перед оформлением заказа заполните профиль.",
        );

        return;
    }

    if (requestInProgress) {
        return;
    }

    requestInProgress = true;

    checkoutButton.disabled = true;
    checkoutButton.textContent =
        "Оформляем заказ...";

    try {
        const order = await requestJson(
            "/orders",
            {
                method: "POST",
                body: JSON.stringify({
                    telegram_id: telegramId,
                    comment: null,
                }),
            },
        );

        await loadCart();

        ordersLoaded = false;

        closeCart();
        openSuccessScreen(order);

        loadOrders(true);
    } catch (error) {
        console.error(error);
        showMessage(error.message);
    } finally {
        requestInProgress = false;

        checkoutButton.disabled =
            cartData.total_quantity === 0;

        checkoutButton.textContent =
            "Оформить заказ";
    }
}


async function initializeApp() {
    showStatus("Загружаем меню...");

    try {
        const results = await Promise.all([
            requestJson("/categories/"),

            telegramId
                ? requestJson(
                    `/cart?telegram_id=${telegramId}`,
                )
                : Promise.resolve({
                    items: [],
                    total_quantity: 0,
                    total_price: 0,
                }),

            loadProfile(),
        ]);

        categories = results[0];
        cartData = results[1];

        renderCartBar();
        renderCartItems();

        if (categories.length === 0) {
            showStatus("Категории пока не добавлены.");
            return;
        }

        renderCategories();

        await selectCategory(categories[0]);
    } catch (error) {
        console.error(error);
        showStatus("Не удалось загрузить меню.");
    }
}


menuNavigationButton.addEventListener(
    "click",
    () => {
        setActivePage("menu");
    },
);

ordersNavigationButton.addEventListener(
    "click",
    () => {
        setActivePage("orders");
    },
);

profileNavigationButton.addEventListener(
    "click",
    () => {
        setActivePage("profile");
    },
);

refreshOrdersButton.addEventListener(
    "click",
    () => {
        loadOrders(true);
    },
);

closeOrderDetailsButton.addEventListener(
    "click",
    closeOrderDetails,
);

orderDetailsOverlay.addEventListener(
    "click",
    (event) => {
        if (event.target === orderDetailsOverlay) {
            closeOrderDetails();
        }
    },
);

editProfileButton.addEventListener(
    "click",
    () => {
        profileForm.classList.remove(
            "profile-form-hidden",
        );

        window.requestAnimationFrame(() => {
            profileForm.scrollIntoView({
                behavior: "smooth",
                block: "start",
            });
        });
    },
);

profileForm.addEventListener(
    "submit",
    saveProfile,
);

openCartButton.addEventListener(
    "click",
    openCart,
);

closeCartButton.addEventListener(
    "click",
    closeCart,
);

cartOverlay.addEventListener(
    "click",
    (event) => {
        if (event.target === cartOverlay) {
            closeCart();
        }
    },
);

clearCartButton.addEventListener(
    "click",
    clearCart,
);

checkoutButton.addEventListener(
    "click",
    checkout,
);

successCloseButton.addEventListener(
    "click",
    closeSuccessScreen,
);

successOverlay.addEventListener(
    "click",
    (event) => {
        if (event.target === successOverlay) {
            closeSuccessScreen();
        }
    },
);

function closeOrderDetails() {
    orderDetailsOverlay.classList.add(
        "order-details-overlay-hidden",
    );
}

function createOrderDetailsItem(item) {
    const element = document.createElement("article");

    element.className = "order-details-item";

    const information = document.createElement("div");

    const name = document.createElement("p");

    name.className = "order-details-item-name";
    name.textContent = item.dish_name;

    const meta = document.createElement("p");

    meta.className = "order-details-item-meta";
    meta.textContent =
        `${item.quantity} × ${formatPrice(item.price)}`;

    information.append(name, meta);

    const total = document.createElement("strong");

    total.className = "order-details-item-total";

    total.textContent = formatPrice(
        item.total_amount ??
        item.price * item.quantity,
    );

    element.append(
        information,
        total,
    );

    return element;
}


function renderOrderDetails(order) {
    orderDetailsTitle.textContent =
        `Заказ №${order.id}`;

    const statusLabels = {
        NEW: "Новый",
        PENDING: "Ожидает подтверждения",
        CONFIRMED: "Подтверждён",
        PREPARING: "Готовится",
        COOKING: "Готовится",
        READY: "Готов",
        DELIVERING: "Доставляется",
        COMPLETED: "Выполнен",
        CANCELLED: "Отменён",
    };

    const normalizedStatus = String(
        order.status || "",
    ).toUpperCase();

    orderDetailsStatus.className =
        `order-status-badge order-status-${normalizedStatus.toLowerCase()}`;

    orderDetailsStatus.textContent =
        statusLabels[normalizedStatus] ||
        normalizedStatus;

    orderDetailsDate.textContent = new Date(
        order.created_at,
    ).toLocaleString("ru-RU");

    orderDetailsItems.innerHTML = "";

    const items = Array.isArray(order.items)
        ? order.items
        : [];

    items.forEach((item) => {
        orderDetailsItems.appendChild(
            createOrderDetailsItem(item),
        );
    });

    const hasComment = Boolean(order.comment);

    orderDetailsCommentBlock.classList.toggle(
        "order-details-block-hidden",
        !hasComment,
    );

    orderDetailsComment.textContent =
        order.comment || "—";

    const address = order.customer?.address;

    orderDetailsAddressBlock.classList.toggle(
        "order-details-block-hidden",
        !address,
    );

    orderDetailsAddress.textContent =
        address || "—";

    orderDetailsTotal.textContent =
        formatPrice(order.total_amount);

    orderDetailsLoading.classList.add(
        "status-hidden",
    );

    orderDetailsLoading.hidden = true;

    orderDetailsContent.classList.remove(
        "order-details-content-hidden",
    );
}

async function openOrderDetails(orderId) {
    orderDetailsOverlay.classList.remove(
        "order-details-overlay-hidden",
    );

    orderDetailsTitle.textContent =
        `Заказ №${orderId}`;

    orderDetailsLoading.classList.remove(
        "status-hidden",
    );

    orderDetailsLoading.hidden = false;

    orderDetailsContent.classList.add(
        "order-details-content-hidden",
    );

    try {
        const order = await requestJson(
            `/orders/history/${orderId}?telegram_id=${telegramId}`,
        );

        renderOrderDetails(order);
    } catch (error) {
        console.error(error);
        showMessage(error.message);
    }
}

function renderOrders() {
    ordersList.innerHTML = "";

    const hasOrders = ordersData.length > 0;

    ordersEmpty.classList.toggle(
        "orders-empty-hidden",
        hasOrders,
    );

    ordersEmpty.hidden = hasOrders;

    if (!hasOrders) {
        return;
    }

    ordersData.forEach((order) => {
        const card = document.createElement("article");

        card.className = "order-card";

        card.addEventListener(
            "click",
            () => {
                openOrderDetails(order.id);
            },
        );

        const title = document.createElement("strong");

        title.textContent = `Заказ №${order.id}`;

        const status = document.createElement("p");

        const statusLabels = {
            NEW: "Новый",
            PENDING: "Ожидает подтверждения",
            CONFIRMED: "Подтверждён",
            PREPARING: "Готовится",
            COOKING: "Готовится",
            READY: "Готов",
            DELIVERING: "Доставляется",
            COMPLETED: "Выполнен",
            CANCELLED: "Отменён",
        };

        const normalizedStatus = String(
            order.status || "",
        ).toUpperCase();

        status.textContent =
            statusLabels[normalizedStatus] ||
            normalizedStatus;
        const total = document.createElement("p");

        total.textContent =
            `Сумма: ${formatPrice(order.total_amount)}`;

        const date = document.createElement("p");

        date.textContent = new Date(
            order.created_at,
        ).toLocaleString("ru-RU");

        card.append(
            title,
            status,
            total,
            date,
        );

        ordersList.appendChild(card);
    });
}


async function loadOrders(force = false) {
    if (!telegramId) {
        ordersLoading.classList.add(
            "status-hidden",
        );

        ordersLoading.hidden = true;
        ordersData = [];
        renderOrders();

        return;
    }

    if (ordersRequestInProgress) {
        return;
    }

    if (ordersLoaded && !force) {
        return;
    }

    ordersRequestInProgress = true;
    refreshOrdersButton.disabled = true;

    if (!ordersLoaded) {
        ordersLoading.classList.remove(
            "status-hidden",
        );

        ordersLoading.hidden = false;
    }

    try {
        ordersData = await requestJson(
            `/orders/history?telegram_id=${telegramId}`,
        );

        ordersLoaded = true;
        renderOrders();
    } catch (error) {
        console.error(error);
        showMessage(error.message);
    } finally {
        ordersRequestInProgress = false;
        refreshOrdersButton.disabled = false;

        ordersLoading.classList.add(
            "status-hidden",
        );

        ordersLoading.hidden = true;
    }
}

setInterval(
    () => {
        const isOrdersPageOpen =
            !ordersPage.classList.contains(
                "page-hidden",
            );

        if (
            isOrdersPageOpen &&
            document.visibilityState === "visible"
        ) {
            loadOrders(true);
        }
    },
    15000,
);

initializeApp();