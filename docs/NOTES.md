# File Directory of OpenSky
The following is a list of the files and what thier intended purposes include:

1. `main.py` starts the app by creating the main window and theme manager
2. `main_window.py` builds the main window and exposes UI elements or small methods for updating them
3. `main_controller.py` connects button clicks and coordinates actions, such as requesting weatehr data or opening settings
4. `settings_dialog.py` contains the settings window
5. `ui/widgets/` cotnains reusable widget-creation code
6. `weather_service.py` makes the weather API request and handles its response
7. `weather_api_data.py` hold weather data structures, parsing, or constants
8. `resources` holds images and other files the app displays or uses
9. `qss` holds the stylesheet

The following is a general diagram of what the file directory looks like:

<!-- Use the Mermaid Live Editor to create the following tree diagram: https://mermaid.live/edit-->

[![](https://mermaid.ink/img/pako:eNqllFtvmzAUx79KdZ6pBxmkwNsueZi0tlI77aFCihx84ljxJbVNKYny3Sfoqm4amEo7b_b_d-6GE9SGIZTgLeJPge3lBj2t9MUfZg6o3b778Pdtb8zUbuS6t-_fvqxu7ldEsXH95vbH6n5UtehMY2ucirw12k9pvX1uNEe8vEPeSGqJ99tp9va546ivjTbzvKiNDuVl1O4D8oBYcTxKJO6JT4NS8J3_30CPbq5U8ujcTBHjiEP7JKbX0yL1O7Tr1tg9WnLo_sUaMeFbG-2tkRJtqHpFhV6_oaMp3or1XmjuyDt4Jqg0PJT5Ndq6FZqZdjKSpJ1pgo_0NxGsfejzBXxXj3Osopry8Gj9DhWuFdU8MKdWMI7B7jaN90aHuxOKcgwjkm5QziBCIzIRmOTLqmbfU2CjvT4q3K0-fb3uf3EQAbeCQeltgxEotIr2Rzj1ThUMY62gvKig__QqqPQZIjhQ_WCMenWzpuE7KLdUOhxEKE_wDGVSZKRYZIvlIs2S5CrJ8wg6KNOMZHEcJ0mapnGR5OcIjkO0mORXaVEUxTL9mKdZvjz_AixMX5s?type=png)](https://mermaid.live/edit#pako:eNqllFtr2zAUx79KOc-uZmd2avttlzwM1hbasYdiCIp1oojIUqpLXSfkuw-7K92YLRd23qT_79yFTlBrhlCCM4g_BbaXG3S0Uhd_mD6gsvvuw9-3vTFd25Hr3r5_-7K6uV-Rho3rN7c_VvejqkGrvalxKvJWKzel9fbZK454eYfcS2qIc9tp9va546iutdLzvKi1CuVl1OwD8oAYcTxKJPaJT4NS8J3730CPdq5U8mjtTBHjiEXzJKbX0yJ1OzTrVps9GnLo_sW8mPCttXJGS4kmVH1DhVq_oaMp3op1TihuyTt4JqjUPJT5Ndq6FYrpdjKSpJ32wUf6mwjWPvT5Ar6rxzm2oYry8GjdDhtcN1TxwJxawTgGu9t457QKdycayjGMSLpBOYMIhchEYJIvq5p9T4GN9vqocLf69PW6_-IgAm4Eg9IZjxE0aBraH-HUO1UwjLWC8qIChlvqpaugUmeI4EDVg9bNq6fRnu-g3FJpcRChPMEzlEmRkWKRLZaLNEuSqyTPI-igTDOSxXGcJGmaxkWSnyM4DtFikl-lRVEUy_Rjnmb58vwLgQpg3g)
