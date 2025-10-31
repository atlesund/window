# Spanish Learning App - Achievement System

## Overview

A Spanish vocabulary learning application inspired by an achievement table. The app uses a gamified, visual approach to language learning with an interactive tile-based interface.

## Core Concept

The application presents language learning as a journey through an achievement map, where users unlock and master different categories of Spanish vocabulary through repetition and consistency.

## User Interface Structure

### 1. Main Achievement Map (Category View)

A draggable canvas displaying category tiles.

**Categories Include:**
- Verbs (Verbos)
- Adjectives (Adjetivos)
- Binding Words (Palabras de Enlace)
- Question Words (Palabras Interrogativas)
- Nouns (Sustantivos)
- Prepositions (Preposiciones)
- Adverbs (Adverbios)
- Common Phrases (Frases Comunes)

**Category Tile States:**
- **Locked**: Category not yet accessible (grayed out)
- **Unlocked**: Category available for practice
- **Progress Indicator**: Visual percentage showing completion (0-100%)

### 2. Word Map (Individual Word View)

Clicking on a category tile navigates to a similar draggable interface, but showing individual words within that category.

**Word Tile Features:**
- Display English word
- Achievement frame color indicating mastery level:
  - **No Frame/Gray**: Not mastered yet
  - **Bronze Frame**: 3 consecutive correct answers
  - **Silver Frame**: 5 consecutive correct answers
  - **Gold Frame**: 10 consecutive correct answers

### 3. Quiz Interface

When clicking on a word tile, users enter the quiz mode.

**Quiz Mechanics:**
- Present the English word
- User types the Spanish translation
- Instant feedback on correctness
- Track consecutive correct answers
- Time-based spacing: answers must be spaced over time (prevents cramming)
- Progress saved automatically

## Achievement System

### Mastery Levels

| Level | Requirement | Visual Indicator |
|-------|-------------|------------------|
| Bronze | 3 consecutive correct answers (with time spacing) | Bronze frame |
| Silver | 5 consecutive correct answers (with time spacing) | Silver frame |
| Gold | 10 consecutive correct answers (with time spacing) | Gold frame |

### Time Spacing Rules

To ensure genuine learning and prevent gaming the system:
- Correct answers must be spaced with a minimum time interval
- Suggested intervals:
  - Between answers 1-3: 1 hour minimum
  - Between answers 4-7: 6 hours minimum
  - Between answers 8-10: 24 hours minimum

These intervals encourage spaced repetition, a proven learning technique.

## Technical Components

### Version 1.0 Scope

#### Component 1: Draggable Background System
- Full-screen draggable canvas
- Smooth panning/dragging mechanics
- Zoom capabilities (optional)
- Reusable component for both category and word views
- Background texture/image support

#### Component 2: Tile System
- Dynamic tile rendering on draggable background
- Tile states: locked, unlocked, progress percentage
- Achievement frames: bronze, silver, gold
- Hover effects and animations
- Click handlers for navigation
- Grid/map layout positioning

#### Component 3: Quiz Interface
- Input field for Spanish translation
- Submit button or Enter key support
- Instant feedback (correct/incorrect)
- Answer validation and comparison logic
- Progress tracking display
- Return to map button

## User Flow

```
Main Map (Categories)
    ↓ (click category)
Word Map (Individual Words)
    ↓ (click word)
Quiz Interface
    ↓ (complete quiz)
Word Map (updated with progress)
    ↓ (back button)
Main Map (updated category progress)
```

## Data Structure

### Category Object
```javascript
{
  id: "verbs",
  name: "Verbs",
  nameSpanish: "Verbos",
  locked: false,
  totalWords: 100,
  wordsCompleted: 25,
  completionPercentage: 25,
  position: { x: 100, y: 200 } // Position on map
}
```

### Word Object
```javascript
{
  id: "hablar",
  english: "to speak",
  spanish: "hablar",
  category: "verbs",
  masteryLevel: "silver", // null, "bronze", "silver", "gold"
  consecutiveCorrect: 5,
  lastAttemptDate: "2025-10-31T10:30:00Z",
  attemptHistory: [
    { date: "2025-10-30T10:30:00Z", correct: true },
    { date: "2025-10-31T10:30:00Z", correct: true }
  ],
  position: { x: 150, y: 250 } // Position on word map
}
```

## Design Inspiration

### Achievement Screen Features to Replicate:
1. **Parchment/textured background**: Creates an immersive feel
2. **Interconnected tiles**: Visual sense of progression
3. **Lock/unlock visual states**: Clear indication of what's accessible
4. **Subtle animations**: Tiles glow or animate when hovering
5. **Tooltips**: Show details on hover (word count, completion, etc.)

## Future Enhancements (Post v1.0)

- Listening practice (audio playback)
- Conjugation practice for verbs
- Sentence construction challenges
- Daily streaks and rewards
- Leaderboards (optional social features)
- AI-powered conversation practice
- Flashcard mode
- Review mode for rusty words
- Custom word lists
- Difficulty levels

## Technology Stack

- **Frontend**: React (already set up)
- **Build Tool**: Vite
- **Styling**: CSS (with potential for Tailwind or styled-components)
- **State Management**: React Context or local state (v1.0), consider Redux/Zustand for larger app
- **Data Persistence**: LocalStorage for v1.0, consider backend (Firebase, Supabase) for multi-device sync
- **Tauri**: Desktop application wrapper (already in project structure)

## Development Phases

### Phase 1: Foundation (MVP)
- [ ] Draggable background component
- [ ] Basic tile rendering
- [ ] Category view with mock data
- [ ] Navigation between views

### Phase 2: Core Functionality
- [ ] Word view implementation
- [ ] Quiz interface
- [ ] Answer validation
- [ ] Progress tracking logic

### Phase 3: Polish
- [ ] Achievement system (bronze/silver/gold)
- [ ] Time-spacing logic
- [ ] Visual polish and animations
- [ ] Data persistence

### Phase 4: Content
- [ ] Populate with Spanish vocabulary data
- [ ] Category organization
- [ ] Word difficulty classification

## Getting Started

```bash
# Navigate to the React app
cd src/spanish-verb-game

# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build
```

## Contributing

This is a personal learning project. Future contributions welcome once core functionality is established.

## License

TBD

