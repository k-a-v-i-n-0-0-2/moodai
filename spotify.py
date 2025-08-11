import streamlit as st

class MusicRecommender:
    def __init__(self):
        self.songs_db = {
            "angry": {
                "English": [
                    {"name": "Stronger", "url": "https://open.spotify.com/track/6QgjcU0zLnzq5OrUoSZ3OK"},
                    {"name": "Lose Yourself", "url": "https://open.spotify.com/track/1Eolhana7nKHYpcYpdVcT5"},
                    {"name": "Smells Like Teen Spirit", "url": "https://open.spotify.com/track/5ghIJDpPoe3CfHMGu71E6T"},
                    {"name": "Killing In The Name", "url": "https://open.spotify.com/track/1d9zLLjLfoJgTQhP1FVi6b"},
                    {"name": "Numb", "url": "https://open.spotify.com/track/2nLtzopw4rPReszdYBJU6h"},
                    {"name": "In The End", "url": "https://open.spotify.com/track/60a0Rd6pjrkxjPbaKzXjfq"},
                    {"name": "Papercut", "url": "https://open.spotify.com/track/1Vej0qeQ8oIwmU1dM3AeuM"},
                    {"name": "DNA", "url": "https://open.spotify.com/track/6HZILIRieu8S0iqY8kIKhj"},
                    {"name": "Black Skinhead", "url": "https://open.spotify.com/track/6B8Be6ljOzmkOmFslEb23P"},
                    {"name": "Bad Guy", "url": "https://open.spotify.com/track/2Fxmhks0bxGSBdJ92vM42m"}
                ],
                "Tamil": [
                    {"name": "Vikram Title Track", "url": "https://open.spotify.com/track/7uGUOCyIZpNcCa0sYrxUAC"},
                    {"name": "Surviva", "url": "https://open.spotify.com/track/4cB3lVkuIE3a1axnDLAvUv"},
                    {"name": "Kuthu Fire", "url": "https://open.spotify.com/track/3k5qFcLKqMjwiP9E8DKi06"},
                    {"name": "Theri Theme", "url": "https://open.spotify.com/track/5iClQGEYpqK9CbdN9LRgvd"},
                    {"name": "Yennai Arindhaal", "url": "https://open.spotify.com/track/3RSGdHtYZUhZYEKrgZ9aEp"},
                    {"name": "Aalaporan Thamizhan", "url": "https://open.spotify.com/track/7DL5dGAFpxVdEXi68TCq2F"},
                    {"name": "Kaala Karikaalan", "url": "https://open.spotify.com/track/1gdxflN3m17vFoUrkx1c5I"},
                    {"name": "Vaaranam Aayiram Theme", "url": "https://open.spotify.com/track/4fC4PVnhZzTYBWqY3co2tH"},
                    {"name": "Singappenney", "url": "https://open.spotify.com/track/2TCykfgkLwQXqj3HDUxKiK"},
                    {"name": "Kabali Neruppu Da", "url": "https://open.spotify.com/track/7EkCiI7lcmO2UKFbOugQcs"}
                ]
            },
            "disgust": {
                "English": [
                    {"name": "Creep - Radiohead", "url": "https://open.spotify.com/track/3HfB5hBU0dmBt8T0iCmH42"},
                    {"name": "Hurt - Johnny Cash", "url": "https://open.spotify.com/track/3KkXRkHbMCARz0aVfEt68P"},
                    {"name": "Boulevard of Broken Dreams", "url": "https://open.spotify.com/track/5Awg8FpD1k3t2Bpmwn0p0f"},
                    {"name": "Mad World", "url": "https://open.spotify.com/track/5oNVf4Yk6TTrfFJUX2q1pI"},
                    {"name": "Toxic", "url": "https://open.spotify.com/track/0J2QdDbelmK0t4I4zHq9r4"},
                    {"name": "Apologize", "url": "https://open.spotify.com/track/7oGzV7KqeWDLfSaEh4EdkR"},
                    {"name": "Back To Black", "url": "https://open.spotify.com/track/3b0w2n93ZfSu3kIAvH4BKN"},
                    {"name": "Jar of Hearts", "url": "https://open.spotify.com/track/6naxalmIoLFWR0siv8dnQQ"},
                    {"name": "Love The Way You Lie", "url": "https://open.spotify.com/track/15JINEqzVMv3SvJTAXAKED"},
                    {"name": "Take Me To Church", "url": "https://open.spotify.com/track/2wM6fgGxg9IGrcJvN7X1fD"}
                ],
                "Tamil": [
                    {"name": "Kadhal Konjam", "url": "https://open.spotify.com/track/4TJ3sHo9fhD9Mf51W8MJ1p"},
                    {"name": "Pacha Elai", "url": "https://open.spotify.com/track/7AJXc5bMyLwpiWe1n0uViI"},
                    {"name": "Ennadi Maayavi Nee", "url": "https://open.spotify.com/track/4ULmYj4osnwtfjrWKaXzF5"},
                    {"name": "Azhagiye", "url": "https://open.spotify.com/track/0Wsm7S2QcS9qRvh7yZBksb"},
                    {"name": "Naan Pizhaippeno", "url": "https://open.spotify.com/track/4DZkNaUeXn9AnUAFV2tSCM"},
                    {"name": "Neethanae", "url": "https://open.spotify.com/track/5hPTrW5TPaYpFyZtFKaCF4"},
                    {"name": "Pogiren", "url": "https://open.spotify.com/track/2zW0m2cyWSP53rmpGkWqf4"},
                    {"name": "Suttrum Vizhi", "url": "https://open.spotify.com/track/2BLxvqknSR9xKjNACMrzEF"},
                    {"name": "Uyire Uyire", "url": "https://open.spotify.com/track/45G7vZkjhzLTfXXrhkTgPi"},
                    {"name": "Kannukkul Kannai", "url": "https://open.spotify.com/track/6XN74YH1YJCDENu3yYNR6q"}
                ]
            },
            "happy": {
                "English": [
                    {"name": "Happy - Pharrell Williams", "url": "https://youtu.be/ZbZSe6N_BXs"},
                    {"name": "Can't Stop the Feeling - Justin Timberlake", "url": "https://youtu.be/ru0K8uYEZWw"},
                    {"name": "Uptown Funk - Bruno Mars", "url": "https://youtu.be/OPf0YbXqDm0"},
                    {"name": "Best Day Of My Life - American Authors", "url": "https://youtu.be/Y66j_BUCBMY"},
                    {"name": "Shake It Off - Taylor Swift", "url": "https://youtu.be/nfWlot6h_JM"},
                    {"name": "Good Life - OneRepublic", "url": "https://youtu.be/q7QQLsC7OE8"},
                    {"name": "Counting Stars - OneRepublic", "url": "https://youtu.be/hT_nvWreIhg"},
                    {"name": "On Top of the World - Imagine Dragons", "url": "https://youtu.be/w5tWYmIOWGk"},
                    {"name": "Sugar - Maroon 5", "url": "https://youtu.be/09R8_2nJtjg"},
                    {"name": "Firework - Katy Perry", "url": "https://youtu.be/QGJuMBdaqIw"}
                ],
                "Tamil": [
                    {"name": "Vaathi Coming - Master", "url": "https://youtu.be/Uz5Lz8J1WbM"},
                    {"name": "Udhungada Sangu - VIP", "url": "https://youtu.be/oc9I8gZrDYA"},
                    {"name": "Dippam Dappam - Kaathuvaakula Rendu Kaadhal", "url": "https://youtu.be/tf_wxeoOaGg"},
                    {"name": "Aaluma Doluma - Vedalam", "url": "https://youtu.be/qfZcxeqa1g4"},
                    {"name": "Appadi Podu - Ghilli", "url": "https://youtu.be/xC7a3nDtE3E"},
                    {"name": "Why This Kolaveri Di - 3", "url": "https://youtu.be/YR12Z8f1Dh8"},
                    {"name": "Jimikki Kammal - Velipadinte Pusthakam", "url": "https://youtu.be/h3hzl3r8qA4"},
                    {"name": "Pudhu Metro Rail - Master", "url": "https://youtu.be/x_UyZCwoW6M"},
                    {"name": "Selfie Pulla - Kaththi", "url": "https://youtu.be/8Z0jJ3_GXjU"},
                    {"name": "Chill Bro - Pattas", "url": "https://youtu.be/s0O7GZdpSg0"}
                ]
            },
            "sad": {
                "English": [
                    {"name": "Let Her Go - Passenger", "url": "https://youtu.be/RBumgq5yVrA"},
                    {"name": "Someone Like You - Adele", "url": "https://youtu.be/hLQl3WQQoQ0"},
                    {"name": "When I Was Your Man - Bruno Mars", "url": "https://youtu.be/ekzHIouo8Q4"},
                    {"name": "Fix You - Coldplay", "url": "https://youtu.be/k4V3Mo61fJM"},
                    {"name": "Stay With Me - Sam Smith", "url": "https://youtu.be/pB-5XG-DbAA"},
                    {"name": "All I Want - Kodaline", "url": "https://youtu.be/n6O8lN8A9NI"},
                    {"name": "Skinny Love - Bon Iver", "url": "https://youtu.be/ssdgFoHLwnk"},
                    {"name": "Let Me Down Slowly - Alec Benjamin", "url": "https://youtu.be/50VNCymT-Cs"},
                    {"name": "Lose You To Love Me - Selena Gomez", "url": "https://youtu.be/zlJDTxahav0"},
                    {"name": "Lovely - Billie Eilish & Khalid", "url": "https://youtu.be/V1Pl8CzNzCw"}
                ],
                "Tamil": [
                    {"name": "Kanave Kanave - David", "url": "https://youtu.be/ODpTY0bzZy4"},
                    {"name": "Enna Solla Pogirai - Kandukondain", "url": "https://youtu.be/fg5Un4M_2Zc"},
                    {"name": "Vinnaithaandi Varuvaayaa - Hosanna", "url": "https://youtu.be/qbajLvuX9Zo"},
                    {"name": "Suttrum Vizhi - Ghajini", "url": "https://youtu.be/nfnlgIDvhwY"},
                    {"name": "Ninaithu Ninaithu - 7G Rainbow Colony", "url": "https://youtu.be/cP19AQbMcTU"},
                    {"name": "Unakkenna Venum Sollu - Yennai Arindhaal", "url": "https://youtu.be/I7kAhMmQxIQ"},
                    {"name": "Pookkal Pookkum - Thamizh", "url": "https://youtu.be/65p4Wr2utjM"},
                    {"name": "Anbil Avan - Vinnaithaandi Varuvaayaa", "url": "https://youtu.be/yij6n9G_zjU"},
                    {"name": "Uyire Uyire - Bombay", "url": "https://youtu.be/3OqjGZzj_Jw"},
                    {"name": "Sutthi Sutthi - Yaaradi Nee Mohini", "url": "https://youtu.be/bkPAbIKly0o"}
                ]
            },
            "fear": {
                "English": [
                    {"name": "Demons - Imagine Dragons", "url": "https://youtu.be/mWRsgZuwf_8"},
                    {"name": "Bury a Friend - Billie Eilish", "url": "https://youtu.be/HUHC9tYz8ik"},
                    {"name": "Creep - Radiohead", "url": "https://youtu.be/XFkzRNyygfk"},
                    {"name": "In the End - Linkin Park", "url": "https://youtu.be/eVTXPUF4Oz4"},
                    {"name": "Everybody's Got to Learn Sometime - Beck", "url": "https://youtu.be/jHPOzQzk9Qo"},
                    {"name": "Tear in My Heart - Twenty One Pilots", "url": "https://youtu.be/nky4me4NP70"},
                    {"name": "Falling - Harry Styles", "url": "https://youtu.be/olGSAVOkkTI"},
                    {"name": "Haunted - Beyoncé", "url": "https://youtu.be/OuA8G14tjmY"},
                    {"name": "Control - Halsey", "url": "https://youtu.be/soYTVnY4RBc"},
                    {"name": "The Sound of Silence - Disturbed", "url": "https://youtu.be/u9Dg-g7t2l4"}
                ],
                "Tamil": [
                    {"name": "Yaaro Ivan - Udhayam NH4", "url": "https://youtu.be/Af-UMj5rp9s"},
                    {"name": "The Theme - Eeram", "url": "https://youtu.be/fGpHzfcMNB0"},
                    {"name": "Kangal Irandal - Subramaniapuram", "url": "https://youtu.be/7nMqhLxzD1M"},
                    {"name": "Kannukulle - Thiruda Thirudi", "url": "https://youtu.be/kzNS3tdnFUw"},
                    {"name": "Pachai Nirame - Alaipayuthey", "url": "https://youtu.be/9MoVyfOXVOQ"},
                    {"name": "Oru Naalil - Pudhupettai", "url": "https://youtu.be/b97yDzmWEow"},
                    {"name": "Uyire En Uyire - Thotti Jaya", "url": "https://youtu.be/Y3SxFOZlFEU"},
                    {"name": "Yedhedho - Lesa Lesa", "url": "https://youtu.be/UjPz3VL-1zU"},
                    {"name": "Engeyum Eppodhum - Nadunisi Naaygal", "url": "https://youtu.be/K9eR2HfZnX8"},
                    {"name": "Kannamma - Rekka", "url": "https://youtu.be/qv_-ERvSltg"}
                ]
            },
            "surprise": {
                "English": [
                    {"name": "Surprise Yourself - Jack Garratt", "url": "https://youtu.be/xR3XQFfS1lY"},
                    {"name": "Thunder - Imagine Dragons", "url": "https://youtu.be/fKopy74weus"},
                    {"name": "Believer - Imagine Dragons", "url": "https://youtu.be/7wtfhZwyrcc"},
                    {"name": "Wow - Post Malone", "url": "https://youtu.be/D-hXLmtkyJc"},
                    {"name": "High Hopes - Panic! At The Disco", "url": "https://youtu.be/IPXIgEAGe4U"},
                    {"name": "Shake It Off - Taylor Swift", "url": "https://youtu.be/nfWlot6h_JM"},
                    {"name": "Sucker - Jonas Brothers", "url": "https://youtu.be/CnAmeh0-E-U"},
                    {"name": "My Songs Know - Fall Out Boy", "url": "https://youtu.be/LkIWmsP3c_s"},
                    {"name": "Don't Start Now - Dua Lipa", "url": "https://youtu.be/oygrmJFKYZY"},
                    {"name": "Electric Feel - MGMT", "url": "https://youtu.be/B9dSYgd5Elk"}
                ],
                "Tamil": [
                    {"name": "Google Google - Thuppakki", "url": "https://youtu.be/wSJeU5pMXGg"},
                    {"name": "Petta Paraak - Petta", "url": "https://youtu.be/FKXSh14svlU"},
                    {"name": "Naanga Vera Maari - Valimai", "url": "https://youtu.be/H3wYn4xE4Tg"},
                    {"name": "Rakita Rakita - Jagame Thandhiram", "url": "https://youtu.be/n0X9fAY5z0I"},
                    {"name": "Singappenney - Bigil", "url": "https://youtu.be/rRzxEiBLQCA"},
                    {"name": "Chumma Kizhi - Darbar", "url": "https://youtu.be/Liy7X58zfjQ"},
                    {"name": "Aathichudi - TN 07 AL 4777", "url": "https://youtu.be/5m3nZm-yo08"},
                    {"name": "Oh Penne - Vanakkam Chennai", "url": "https://youtu.be/IhIefR3q8Oc"},
                    {"name": "Therikkudhu Masss - Masss", "url": "https://youtu.be/9KmChFQh_4M"},
                    {"name": "Surviva - Vivegam", "url": "https://youtu.be/k-sTejvSzGo"}
                ]
            },
            "neutral": {
                "English": [
                    {"name": "Photograph - Ed Sheeran", "url": "https://youtu.be/nSDgHBxUbVQ"},
                    {"name": "Counting Stars - OneRepublic", "url": "https://youtu.be/hT_nvWreIhg"},
                    {"name": "Perfect - Ed Sheeran", "url": "https://youtu.be/2Vv-BfVoq4g"},
                    {"name": "Let Me Love You - DJ Snake", "url": "https://youtu.be/pJk0p-98Xzc"},
                    {"name": "Cold - Maroon 5", "url": "https://youtu.be/ih7N9-VZxR0"},
                    {"name": "Clocks - Coldplay", "url": "https://youtu.be/d020hcWA_Wg"},
                    {"name": "Yellow - Coldplay", "url": "https://youtu.be/yKNxeF4KMsY"},
                    {"name": "Gravity - John Mayer", "url": "https://youtu.be/7VBex8zbDRs"},
                    {"name": "Budapest - George Ezra", "url": "https://youtu.be/VHrLPs3_1Fs"},
                    {"name": "Home - Michael Bublé", "url": "https://youtu.be/7-pc1Jp-Sw8"}
                ],
                "Tamil": [
                    {"name": "Munbe Vaa - Sillunu Oru Kaadhal", "url": "https://youtu.be/_Mtdj9EqNJg"},
                    {"name": "Ennodu Nee Irundhaal - I", "url": "https://youtu.be/F9RKMJVsXmg"},
                    {"name": "Vinnaithaandi Varuvaayaa - Omana Penne", "url": "https://youtu.be/Zqr45xGhtBE"},
                    {"name": "Innum Konjam Naeram - Mariyan", "url": "https://youtu.be/Ia7MWsRWPLo"},
                    {"name": "Neethane - Mersal", "url": "https://youtu.be/vuEQixrBKCc"},
                    {"name": "Pookkal Pookkum - Thamizh", "url": "https://youtu.be/65p4Wr2utjM"},
                    {"name": "Malargale - Love Birds", "url": "https://youtu.be/Vva8yU-QAOY"},
                    {"name": "Kanaa Kaanum Kaalangal - 7G Rainbow Colony", "url": "https://youtu.be/oULG0Trke8U"},
                    {"name": "Kadhal Sadugudu - Alaipayuthey", "url": "https://youtu.be/nMBMQ1iHL44"},
                    {"name": "Yaaro Yaarodi - Alaipayuthey", "url": "https://youtu.be/4nI-iT0ieyo"}
                ]
            }
        }

    def get_recommendations(self, emotion):
        """Returns all language songs for an emotion"""
        return {
            "English": self._get_songs("English", emotion),
            "Tamil": self._get_songs("Tamil", emotion),
            "Hindi": self._get_songs("Hindi", emotion)
        }

    def _get_songs(self, language, emotion):
        """Helper to get songs for one language"""
        return self.songs_db.get(emotion.lower(), {}).get(language, [])

# Example usage and Streamlit app
def main():
    st.title("🎵 Music Recommender by Emotion")
    st.write("Select your current emotion and get personalized music recommendations!")
    
    # Initialize the recommender
    recommender = MusicRecommender()
    
    # Emotion selection
    emotions = ["angry", "disgust", "happy", "sad", "fear", "surprise", "neutral"]
    selected_emotion = st.selectbox("How are you feeling?", emotions, format_func=str.title)
    
    # Language selection
    languages = ["English", "Tamil"]
    selected_language = st.selectbox("Preferred language:", languages)
    
    if st.button("Get Recommendations"):
        recommendations = recommender.get_recommendations(selected_emotion)
        songs = recommendations.get(selected_language, [])
        
        if songs:
            st.subheader(f"{selected_language} songs for when you're feeling {selected_emotion}:")
            
            for i, song in enumerate(songs, 1):
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.write(f"{i}. **{song['name']}**")
                with col2:
                    st.link_button("🎵 Listen", song['url'])
        else:
            st.warning(f"No {selected_language} songs found for {selected_emotion} emotion.")
    
    # Display some stats
    st.sidebar.header("📊 Database Stats")
    total_songs = sum(len(songs) for emotion_data in recommender.songs_db.values() 
                     for songs in emotion_data.values())
    st.sidebar.metric("Total Songs", total_songs)
    st.sidebar.metric("Emotions", len(recommender.songs_db))
    st.sidebar.metric("Languages", len(["English", "Tamil"]))

if __name__ == "__main__":
    main()