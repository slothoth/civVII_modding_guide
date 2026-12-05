Firaxis provides official modding documentation with the **Civilization VII Modding SDK**, which you can install from the Tools section of your Steam library. It covers:
- **Getting Started**: setting up your tools, the important folders, and the recommended [[AppOptions.txt]] settings.
- **modinfo Files**: every part of the .modinfo format, including all the Action types and Criteria. The best reference once you've done [[Hello World. The Simplest Mod|Hello World]].
- **Database Modding**: XML and SQL for the gameplay database, and reading Database.log.
- **The Modifier System**: Firaxis' own explanation of modifiers, a good companion to [[Modifiers]].
- **Narrative Events**: how narrative events and their choices are set up.


Firaxis' TypeScript source for the UI is also worth having, which comes along with the dev tools. It's far more readable than the Javascript the game actually runs, as it keeps types and comments, so when you're trying to understand a piece of UI code, look for its `.ts` version first.
