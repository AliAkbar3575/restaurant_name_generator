from backend import get_restaurant_name, get_menu_items
import streamlit as st


def main():
    st.title("Restaurant Name and Menu Generator")

    cuisine = st.sidebar.selectbox("Pick a cuisine: ", ["Chinese", "Mexican", "Bengali", "Pakistani", "Italian"])

#   if st.sidebar.button("Generate")
    if cuisine:
        restaurant_name = get_restaurant_name(cuisine)
        menu_items = get_menu_items(restaurant_name, cuisine)

        st.write(f"Restaurant Name: {restaurant_name}")
        st.write("Menu Items:")
        st.write(menu_items)

if __name__ == "__main__":
    main()