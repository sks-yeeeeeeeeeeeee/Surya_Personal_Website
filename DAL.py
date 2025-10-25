import sqlite3
import os
from typing import List, Dict, Optional

class DataAccessLayer:
    def __init__(self, db_path: str = "projects.db"):
        """Initialize the Data Access Layer with database path."""
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database and create tables if they don't exist."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Create projects table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    image_filename TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Insert sample data if table is empty
            cursor.execute('SELECT COUNT(*) FROM projects')
            count = cursor.fetchone()[0]
            
            if count == 0:
                sample_projects = [
                    ('Case Analytics Ops Dashboard', 
                     'Ops dashboard to monitor case flow and KPIs. Data pipeline in SQL/Python with clear stakeholder views. Reduced decision cycle time by ~12–18% and improved visibility of leading indicators.',
                     'analytics-final.svg'),
                    ('AI Strategy Simulator', 
                     'Scenario inputs with a simple scoring model to prioritize initiatives and reduce time-to-insight. Faster alignment on initiative prioritization and reduced time-to-insight for early-stage decisions.',
                     'project2.svg')
                ]
                
                cursor.executemany('''
                    INSERT INTO projects (title, description, image_filename)
                    VALUES (?, ?, ?)
                ''', sample_projects)
            
            conn.commit()
    
    def get_connection(self) -> sqlite3.Connection:
        """Get a database connection."""
        return sqlite3.connect(self.db_path)
    
    def get_all_projects(self) -> List[Dict]:
        """Retrieve all projects from the database."""
        with self.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM projects ORDER BY created_at DESC')
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def get_project_by_id(self, project_id: int) -> Optional[Dict]:
        """Retrieve a specific project by ID."""
        with self.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM projects WHERE id = ?', (project_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def add_project(self, title: str, description: str, image_filename: str) -> int:
        """Add a new project to the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO projects (title, description, image_filename)
                VALUES (?, ?, ?)
            ''', (title, description, image_filename))
            conn.commit()
            return cursor.lastrowid
    
    def update_project(self, project_id: int, title: str, description: str, image_filename: str) -> bool:
        """Update an existing project."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE projects 
                SET title = ?, description = ?, image_filename = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (title, description, image_filename, project_id))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_project(self, project_id: int) -> bool:
        """Delete a project from the database."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM projects WHERE id = ?', (project_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def search_projects(self, search_term: str) -> List[Dict]:
        """Search projects by title or description."""
        with self.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM projects 
                WHERE title LIKE ? OR description LIKE ?
                ORDER BY created_at DESC
            ''', (f'%{search_term}%', f'%{search_term}%'))
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def get_available_images(self) -> List[str]:
        """Get list of available image files in static/images directory."""
        images_dir = os.path.join(os.path.dirname(__file__), 'static', 'images')
        if not os.path.exists(images_dir):
            return []
        
        image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.svg', '.webp'}
        image_files = []
        
        for filename in os.listdir(images_dir):
            if any(filename.lower().endswith(ext) for ext in image_extensions):
                image_files.append(filename)
        
        return sorted(image_files)
