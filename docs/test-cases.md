# Test cases

Each ID matches the automated test function with the same prefix (e.g. `test_tc08_...`).

| ID | Area | Scenario | Steps | Expected result |
|---|---|---|---|---|
| TC01 | Home | Home page loads | Open home page | Logo visible; title contains "Your Store" |
| TC02 | Home | Featured products | Open home page | At least 4 product cards shown |
| TC03 | Home | Category menu | Open home page | Menu has Desktops, Laptops & Notebooks, Components |
| TC04 | Search | Header search | Search "MacBook" from header | "MacBook" listed; every result name contains "macbook" |
| TC05 | Search | Case-insensitive | Search "IPHONE", then "iphone" | Same results, including "iPhone" |
| TC06 | Search | No match | Search a nonsense term | No product cards; "no product that matches" message |
| TC07 | Product | Product details | Open MacBook from results | Name is "MacBook"; price starts with "$" |
| TC08 | Cart | Add to cart | Add MacBook (qty 1) | Success alert names MacBook |
| TC09 | Cart | Cart contents | Add MacBook (qty 2), open cart | MacBook listed with quantity 2 |
| TC10 | Cart | Update quantity | Set quantity to 3, update | "Modified" alert; quantity 3 after reload |
| TC11 | Cart | Remove item | Remove the only item | "Your shopping cart is empty!" |
| TC12 | Cart | Fresh session | Open cart in a new session | Cart is empty |
| TC13 | Account | Register | Submit valid details + agree | "Your Account Has Been Created!" |
| TC14 | Account | Privacy agreement required | Submit without ticking agree | Warning mentions Privacy Policy |
| TC15 | Account | Invalid email | Submit "not-an-email" | Browser blocks submission with an email validation message; stays on register page |
| TC16 | Account | Duplicate email | Register, log out, register same email | "already registered" warning |
| TC17 | Account | Login / logout | Register, log out, log in | Logout page shown, then My Account after login |
| TC18 | Account | Wrong password | Log in with unknown credentials | "No match for E-Mail Address and/or Password" |
| TC19 | Catalog | Category page | Open the Desktops category | Heading "Desktops"; at least one product |
| TC20 | Catalog | Sort by price | Desktops, sort Price (Low > High) | Displayed prices are non-decreasing |
| TC21 | Catalog | Sort by name | Desktops, sort Name (A - Z) | Product names in alphabetical order |
| TC22 | Catalog | Currency switch | Pick Euro in the header currency menu | Every featured price shows "€" and no "$" |
| TC23 | Catalog | Product comparison | Add MacBook to comparison, open comparison page | Success alert; "Product Comparison" lists MacBook |
| TC24 | Wishlist | Guest wishlist | Add MacBook to wish list while logged out | Alert asks the guest to log in or register |
| TC25 | Wishlist | Customer wishlist | Register, add MacBook to wish list | "Success: You have added MacBook to your wish list" |
| TC26 | Checkout | Checkout entry | Add MacBook, open checkout | Heading "Checkout"; guest and register options offered |
