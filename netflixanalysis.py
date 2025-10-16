import pandas as pd

class NetflixAnalysis:
    
    def main(self):
        self.raw_data = pd.read_csv("netflix_titles.csv")
        self.cleaned_data = self.raw_data.drop(columns=["show_id"])
        self.main_menu()
        
    def main_menu(self):
        running = True
        while running:
            try:
                main_menu_option = int(input("""
===================== 🎬 NETFLIX DATA ANALYSIS MENU =====================

1️⃣  View All Titles  
2️⃣  Search by Title 🔍  
3️⃣  Filter by Type (Movies / TV Shows) 🎞️  
4️⃣  Browse by Country 🌍   
5️⃣  Filter by Release Year 📅  
6️⃣  Filter by Rating 🔢
7️⃣  Find by Director or Cast Member 🎥 
8️⃣  Exit 🚪
=======================================================================
Select Your Option (1-10) --> """))
                if main_menu_option == 1:
                    self.view_all_titles()
                elif main_menu_option == 2:
                    self.search_by_title()
                elif main_menu_option == 3:
                    self.filter_by()
                elif main_menu_option == 4:
                    self.browse_country()
                elif main_menu_option == 5:
                    self.filter_by_release()
                elif main_menu_option == 6:
                    self.filter_by_rating()
                elif main_menu_option == 7:
                    self.find_by_director()
                elif main_menu_option == 8:
                    print("Thanks for using Bye!!")
                    running = True
                    break
            except Exception as e:
                print(f"Error in main_menu {e}")
                
    def view_all_titles(self):
        self.titles = self.cleaned_data["title"]
        print(self.titles.head(5))
        
    def search_by_title(self):
        user_title = input("Enter a title to search: ").lower().strip()
        # Filter where title matches (case-insensitive)
        matches = self.cleaned_data[self.cleaned_data["title"].str.lower() == user_title]
        if not matches.empty:
            print("\n🎬 Movie/Show Found!\n")
            for index, row in matches.iterrows():
                print(f"Title: {row['title']}\tType: {row['type']}")
                print(f"Director: {row['director']}\tCast: {row['cast']}")
                print(f"Country: {row['country']}\tDate Added: {row['date_added']}")
                print(f"Release Year: {row['release_year']}\tRating: {row['rating']}")
                print(f"Duration: {row['duration']}\tGenre: {row['listed_in']}")
                print(f"Description: {row['description']}")
                print("-" * 50)
        else:
            print("❌ Title not found!")
        
    def filter_by(self):
        running = True
        while running: 
            try:
                user_filter_choice = int(input("""=== FILTER BY MOVIES/SHOWS ===
1: Movies
2: Shows
3: Return to Main Menu
Enter Your Choice (1-2) --> """))
                if user_filter_choice == 1:
                    filtered = self.cleaned_data[self.cleaned_data["type"].str.lower() == "movie"]
                elif user_filter_choice == 2:
                    filtered = self.cleaned_data[self.cleaned_data["type"].str.lower() == "tv show"]
                elif user_filter_choice == 3:
                    print("Returning To Main Menu")
                    running = False
                    break
                if not filtered.empty:
                    for index, row in filtered.head(5).iterrows():
                        print(f"Title: {row['title']}")
                        print(f"Type: {row['type']}")
                        print(f"Director: {row['director']}")
                        print(f"Cast: {row['cast']}")
                        print(f"Country: {row['country']}")
                        print(f"Date Added: {row['date_added']}")
                        print(f"Release Year: {row['release_year']}")
                        print(f"Rating: {row['rating']}")
                        print(f"Duration: {row['duration']}")
                        print(f"Genre: {row['listed_in']}")
                        print(f"Description: {row['description']}")
                        print("-" * 50)
                        
            except Exception as e:
                print(f"Error in filter_by {e}")
                
    def browse_country(self):
        user_country = input("Enter a country to search: ").lower().strip()
        matches = self.cleaned_data[self.cleaned_data["country"].str.lower() == user_country]
        if not matches.empty: 
            print(f"5 {user_country} Movies/Shows are:")
            for idx, row in matches.head(5).iterrows():
                print(f"Title: {row['title']}\tType: {row['type']}")
                print(f"Director: {row['director']}\tCast: {row['cast']}")
                print(f"Country: {row['country']}\tDate Added: {row['date_added']}")
                print(f"Release Year: {row['release_year']}\tRating: {row['rating']}")
                print(f"Duration: {row['duration']}\tGenre: {row['listed_in']}")
                print(f"Description: {row['description']}")
                print("-" * 50)
        else:
            print("No Show/Movie Related To This Country Found!!")
            
    def filter_by_release(self):
        user_year = int(input("Enter Year Only (e.g; 2025) --> "))
        matches = self.cleaned_data[self.cleaned_data["release_year"] == user_year]
        if not matches.empty: 
            print(f"5 {user_year} Movies/Shows are:")
            for idx, row in matches.head(5).iterrows():
                print(f"Title: {row['title']}\tType: {row['type']}")
                print(f"Director: {row['director']}\tCast: {row['cast']}")
                print(f"Country: {row['country']}\tDate Added: {row['date_added']}")
                print(f"Release Year: {row['release_year']}\tRating: {row['rating']}")
                print(f"Duration: {row['duration']}\tGenre: {row['listed_in']}")
                print(f"Description: {row['description']}")
                print("-" * 50)
        else:
            print("No Show/Movie Related To This Year Found!!")
            
    def filter_by_rating(self):
        ratings = {
        "TV-MA": "Mature Audience Only (Adults 18+)",
        "TV-14": "Parents Strongly Cautioned (Teens 14+)",
        "TV-PG": "Parental Guidance Suggested (Children 10+)",
        "TV-Y": "All Children",
        }
        running = True
        while running:
            try:
                user_rating_choice = str(input("""=== RATINGS ===
-> Adult Shows (TV-MA)
-> Teens (TV-14)
-> Parental Guidance (TV-PG)
-> All Ages (TV-Y)
-> Return to Main Menu (Q/q)
Enter Your Choice --> """)).upper()
                if user_rating_choice.lower() == 'q':
                    print("Returning To Main Menu!!")
                    running = False
                    break
                else:      
                    if user_rating_choice in ratings.keys():
                        matches = self.cleaned_data[self.cleaned_data["rating"].str.upper() == user_rating_choice]
                    else:
                        print("No Such Rating Found") 
                    
                    if not matches.empty:
                        print(f"5 {user_rating_choice} Movies/Shows are:")
                        for idx, row in matches.head(5).iterrows():
                            print(f"Title: {row['title']}\tType: {row['type']}")
                            print(f"Director: {row['director']}\tCast: {row['cast']}")
                            print(f"Country: {row['country']}\tDate Added: {row['date_added']}")
                            print(f"Release Year: {row['release_year']}\tRating: {row['rating']}")
                            print(f"Duration: {row['duration']}\tGenre: {row['listed_in']}")
                            print(f"Description: {row['description']}")
                            print("-" * 50)
                    else:
                        print("No Show/Movie Related To This Year Found!!")
            except Exception as e:
                print(f"Error in filter_by_rating {e}")
                
    def find_by_director(self):
        user_director_entry = str(input("Enter Director Name --> ")).lower().strip()
        matches = self.cleaned_data[self.cleaned_data["director"].str.lower() == user_director_entry]
        if not matches.empty:
            print(f"All {user_director_entry} Movies/Shows are:")
            for idx, row in matches.head(5).iterrows():
                print(f"Title: {row['title']}\tType: {row['type']}")
                print(f"Director: {row['director']}\tCast: {row['cast']}")
                print(f"Country: {row['country']}\tDate Added: {row['date_added']}")
                print(f"Release Year: {row['release_year']}\tRating: {row['rating']}")
                print(f"Duration: {row['duration']}\tGenre: {row['listed_in']}")
                print(f"Description: {row['description']}")
                print("-" * 50)
        else:
            print("No Show/Movie Related To This Year Found!!")
            
                
#instance of the class
if __name__=="__main__":
    netflix_analysis = NetflixAnalysis()
    netflix_analysis.main()