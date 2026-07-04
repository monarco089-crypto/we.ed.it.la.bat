from typing import Dict, Optional, List
import numpy as np


class Director:
    """
    Wählt Clips für ein Musikvideo basierend auf Audio-Features und Director-Stil aus.

    Diese Klasse ist das Herzstück von WE.ED.IT und kombiniert:
    - **Semantische Ähnlichkeit** (CLIP, AVD, TF-IDF)
    - **Energie-Matching** (RMS, BPM)
    - **Diversität** (Vermeidung von Wiederholungen)
    - **Motion-Kontinuität** (Bewegungsfluss zwischen Clips)
    - **Lernender Selektor** (RL-Bandit für Clip-Auswahl)
    - **Director-Styles** (Genre-spezifische Präferenzen)

    Attributes:
        cfg (Config): Hauptkonfiguration
        paths (List[str]): Liste aller verfügbaren Clip-Pfade
        vectors (np.ndarray): Matrix der Clip-Vektoren (AVD oder 9D)
        durations (np.ndarray): Dauer jedes Clips
        motions (np.ndarray): Motion-Score jedes Clips
        use_counts (np.ndarray): Nutzungshäufigkeit jedes Clips
        last_used (np.ndarray): Zeitstempel der letzten Nutzung
        clip_embeddings (np.ndarray): CLIP-Embeddings der Clips (falls aktiviert)
        motion_vectors (np.ndarray): Motion-Vektoren der Clips
        color_hists (np.ndarray): Farbhistogramme der Clips
        learner (LearnedSelector): Lernender Selektor (falls aktiviert)
        cooldown_seconds (float): Cooldown in Sekunden für Clips
        _used (List[str]): Geschichte der verwendeten Clips
        _path_to_idx (Dict[str, int]): Mapping von Pfad zu Index
        _last_vec (np.ndarray): Letzter ausgewählter Vektor (für Kontinuität)
        _last_motion_vec (np.ndarray): Letzter Motion-Vektor
        _last_rhythm_vec (np.ndarray): Letzter Rhythm-Vektor

    Methods:
        select(vibe, section, min_dur, clip_idx, segment_start, beat_idx):
            Wählt einen Clip für ein Segment aus.
        motion_of(path):
            Gibt den Motion-Score eines Clips zurück.
        select_for_script(scene, vibe, section):
            Wählt einen Clip für eine Skript-Szene aus.
    """

    def __init__(
        self,
        clip_db: Dict[str, dict],
        cfg,
        weights: Optional[dict] = None,
        target_genre: str = "other",
        song_query: str = "",
        total_duration: float = 0.0,
        bpm: float = 120.0,
        audio_analysis=None,
        director_style=None,
        metaphor_texts: Optional[List[str]] = None,
    ):
        """
        Initialisiert den Director.

        Args:
            clip_db (Dict[str, dict]): Datenbank aller Clips mit Metadaten
            cfg (Config): Hauptkonfiguration
            weights (Optional[dict]): Gewichte für die Auswahl (semantic, energy, etc.)
            target_genre (str): Ziel-Genre (z.B. "electronic")
            song_query (str): Suchbegriff für den Song (Titel, Künstler, etc.)
            total_duration (float): Gesamtlänge des Songs
            bpm (float): BPM des Songs
            audio_analysis (Optional[AudioAnalysis]): Analysiertes Audio-Objekt
            director_style (Optional[DirectorStyle]): Gewählter Director-Stil
            metaphor_texts (Optional[List[str]]): LLM-generierte Metaphern
        """
        # Minimal initialization; real implementation will fill arrays from clip_db
        self.cfg = cfg
        self.clip_db = clip_db
        self.paths = list(clip_db.keys())
        n = len(self.paths)
        self.vectors = np.zeros((n, 3), dtype=float)  # placeholder AVD or 9D
        self.durations = np.zeros(n, dtype=float)
        self.motions = np.zeros(n, dtype=float)
        self.use_counts = np.zeros(n, dtype=int)
        self.last_used = np.zeros(n, dtype=float)
        self.clip_embeddings = [None] * n
        self.motion_vectors = [None] * n
        self.color_hists = [None] * n
        self.learner = None
        self.cooldown_seconds = 0.0
        self._used: List[str] = []
        self._path_to_idx: Dict[str, int] = {p: i for i, p in enumerate(self.paths)}
        self._last_vec = None
        self._last_motion_vec = None
        self._last_rhythm_vec = None

    def select(self, vibe: np.ndarray, section: str = "verse",
               min_dur: float = 0.0, clip_idx: int = 0,
               segment_start: float = 0.0, beat_idx: int = 0) -> Optional[str]:
        """
        Wählt einen Clip für ein Segment aus.

        Args:
            vibe (np.ndarray): AVD- oder 9D-Vektor der aktuellen Szene
            section (str): Abschnitt (intro, verse, chorus, etc.)
            min_dur (float): Mindestdauer des Clips
            clip_idx (int): Index des aktuellen Segments
            segment_start (float): Startzeit des Segments
            beat_idx (int): Index des aktuellen Beats

        Returns:
            Optional[str]: Pfad zum ausgewählten Clip oder None

        Algorithm:
            1. Prüfe, ob der aktuelle Clip gehalten werden soll (Hold-Beats)
            2. Berechne Scores für alle Clips:
               - AVD-Ähnlichkeit
               - Energie-Ähnlichkeit
               - Motion-Bonus (für Flow)
               - Motion-Kontinuität (Bewegungsrichtung)
               - Diversität (Vermeidung von Wiederholungen)
               - Usage-Penalty (häufig genutzte Clips)
               - Story-Bonus (Passend zur Song-Position)
               - Metaphern-Bonus (LLM-generierte Beschreibungen)
               - Learned-Selector-Score (RL-gelernt)
               - Lyric-Semantik (CLIP-Embeddings der Lyrics)
               - TF-IDF-Score
            3. Wende Cooldown an (falls aktiviert)
            4. Wähle Clip mit höchstem Score
            5. Aktualisiere _last_vec, _last_motion_vec, etc.
        """
        # Placeholder selection: pick the least-used clip that satisfies min_dur
        for p in self.paths:
            info = self.clip_db.get(p, {})
            dur = info.get("duration", 0.0)
            if dur >= min_dur:
                idx = self._path_to_idx[p]
                # naive: prefer clips with lowest use count
                if self.use_counts[idx] == int(self.use_counts.min()):
                    self.use_counts[idx] += 1
                    self._used.append(p)
                    return p
        return None

    def motion_of(self, path: str) -> float:
        """
        Gibt den Motion-Score eines Clips zurück.

        Args:
            path (str): Pfad zum Clip

        Returns:
            float: Motion-Score (0-1)
        """
        idx = self._path_to_idx.get(path)
        if idx is None:
            return 0.0
        return float(self.motions[idx])
