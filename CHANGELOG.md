[Unreleased]
Added
- Placeholder for new features.

Changed
- Placeholder for changes in existing functionality.

Fixed
- Placeholder for bug fixes.

[1.1.0] - 2025-08-31
Added
- AI-powered book recommendation using Transformers (GPT-2 / DistilGPT-2).
- Support for recommendations based on Author, Genre, or Mood.
- Popular Picks section with curated book suggestions.
- Regex-based parsing of model output to extract book titles.

Changed
- Switched from GPT-2 to DistilGPT-2 for faster local inference.
- Improved book title extraction to remove duplicates and extra characters.
- Updated UI with Streamlit layout and better user prompts.

Fixed
- Fixed warning when user input is empty.
- Fixed extraction issues where model output contained extra text.

[1.0.0] - 2025-08-30
Added
- Initial release of AI Book Recommendation Bot.
- Streamlit web interface for user interaction.
- Selection for recommendation type (Author, Genre, Mood).
- Text input for user query and button to fetch recommendations.
- Local caching of the Transformers model for faster subsequent loads.
