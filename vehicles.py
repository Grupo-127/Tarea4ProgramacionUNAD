"""
Intelligent Vehicles System
Programming Course - Phase 3

This module demonstrates inheritance, polymorphism and method overloading in Python.
It contains:
- A base Vehicle class and specialized subclasses for different vehicle types
- An interactive graphical interface using Tkinter

Execute this file to launch the GUI application or run demos.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext


# ============================================================================
# VEHICLE CLASSES (Base + Subclasses)
# ============================================================================

class Vehiculo:
    """
    Base class representing a generic vehicle.
    
    Attributes:
        marca (str): The vehicle brand
        modelo (str): The vehicle model
        velocidad_actual (int): Current speed in km/h
    """

    def __init__(self, marca, modelo):
        """
        Initialize a vehicle with brand and model.
        
        Args:
            marca (str): Vehicle brand
            modelo (str): Vehicle model
        """
        self.marca = marca
        self.modelo = modelo
        self.velocidad_actual = 0

    def acelerar(self, turbo=False, terreno="normal"):
        """
        Accelerate the vehicle with optional turbo and terrain considerations.
        
        Method overloading example:
        - acelerar() - basic acceleration
        - acelerar(turbo=True) - fast acceleration
        - acelerar(turbo=True, terreno="pista") - with terrain modification
        
        Args:
            turbo (bool): Enable turbo mode for extra acceleration
            terreno (str): Terrain type: "normal", "montaña", or "pista"
        """
        incremento = 10

        if turbo:
            incremento += 10

        if terreno == "montaña":
            incremento -= 3
        elif terreno == "pista":
            incremento += 5

        self.velocidad_actual += incremento
        return f"{self.marca} {self.modelo} accelerated to {self.velocidad_actual} km/h"

    def detener(self):
        """Stop the vehicle and reset speed to 0."""
        self.velocidad_actual = 0
        return f"{self.marca} {self.modelo} has stopped."

    def obtener_informacion(self):
        """
        Get vehicle information including brand, model and current speed.
        
        Returns:
            str: Formatted vehicle information
        """
        return f"Vehicle: {self.marca} {self.modelo} | Speed: {self.velocidad_actual} km/h"


class AutoElectrico(Vehiculo):
    """
    Electric car that accelerates smoothly and prioritizes energy efficiency.
    Overrides acceleration behavior for smoother, more controlled acceleration.
    """

    def acelerar(self, turbo=False, terreno="normal"):
        """
        Accelerate smoothly with less power increase in difficult terrains.
        
        Args:
            turbo (bool): Enable turbo mode (limited effect on electric vehicles)
            terreno (str): Terrain type affecting acceleration
        """
        incremento = 8

        if turbo:
            incremento += 6

        if terreno == "montaña":
            incremento -= 2
        elif terreno == "pista":
            incremento += 3

        self.velocidad_actual += incremento
        return f"Electric Car {self.marca} {self.modelo} accelerated smoothly to {self.velocidad_actual} km/h"

    def detener(self):
        """Stop the electric car silently."""
        self.velocidad_actual = 0
        return f"Electric Car {self.marca} {self.modelo} stopped silently."


class Moto(Vehiculo):
    """
    Motorcycle that accelerates quickly but is more sensitive to terrain.
    Overrides acceleration for rapid response and higher base speed gains.
    """

    def acelerar(self, turbo=False, terreno="normal"):
        """
        Accelerate very quickly with significant terrain impact.
        
        Args:
            turbo (bool): Enable turbo mode for extreme acceleration
            terreno (str): Terrain type significantly affects motorcycle speed
        """
        incremento = 15

        if turbo:
            incremento += 10

        if terreno == "montaña":
            incremento -= 5
        elif terreno == "pista":
            incremento += 8

        self.velocidad_actual += incremento
        return f"Motorcycle {self.marca} {self.modelo} accelerated quickly to {self.velocidad_actual} km/h"

    def detener(self):
        """Stop the motorcycle."""
        self.velocidad_actual = 0
        return f"Motorcycle {self.marca} {self.modelo} stopped."


class Camion(Vehiculo):
    """
    Truck that accelerates slowly due to its weight.
    Overrides acceleration for realistic heavy vehicle behavior.
    """

    def acelerar(self, turbo=False, terreno="normal"):
        """
        Accelerate slowly due to heavy weight and payload.
        
        Args:
            turbo (bool): Enable turbo mode (limited effect due to weight)
            terreno (str): Terrain type affecting acceleration significantly
        """
        incremento = 5

        if turbo:
            incremento += 3

        if terreno == "montaña":
            incremento -= 2
        elif terreno == "pista":
            incremento += 2

        self.velocidad_actual += incremento
        return f"Truck {self.marca} {self.modelo} accelerated slowly to {self.velocidad_actual} km/h"

    def detener(self):
        """Stop the truck."""
        self.velocidad_actual = 0
        return f"Truck {self.marca} {self.modelo} stopped."


# ============================================================================
# GRAPHICAL USER INTERFACE (Tkinter)
# ============================================================================

class VehiclesGUI:
    """
    GUI application for the Intelligent Vehicles System.
    Manages interaction with vehicle objects through a Tkinter interface.
    """

    def __init__(self, root):
        """
        Initialize the GUI application.
        
        Args:
            root (tk.Tk): The root window object
        """
        self.root = root
        self.root.title("Intelligent Vehicles System")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        
        # Initialize vehicles list
        self.vehicles_list = [
            AutoElectrico("Tesla", "Model 3"),
            Moto("Yamaha", "R6"),
            Camion("Volvo", "FH16")
        ]
        
        self.current_vehicle = self.vehicles_list[0]
        
        # Apply modern styling
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Store reference to main content frame for scrolling
        self.main_content_frame = None
        
        # Create GUI components
        self.create_widgets()
        self.update_info_display()

    def create_widgets(self):
        """Create and layout all GUI widgets."""
        
        # ===== HEADER =====
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        header_label = tk.Label(
            header_frame,
            text="Intelligent Vehicles System",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        header_label.pack(pady=15)

        # ===== CANVAS WITH SCROLLBAR =====
        canvas_frame = tk.Frame(self.root)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)

        # Create canvas
        canvas = tk.Canvas(canvas_frame, bg=self.root.cget("bg"), highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        
        # Create main content frame inside canvas
        self.main_content_frame = tk.Frame(canvas)
        self.main_content_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        # Place the frame in the canvas
        canvas.create_window((0, 0), window=self.main_content_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Enable mousewheel scrolling
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        # ===== VEHICLE SELECTION FRAME =====
        selection_frame = ttk.LabelFrame(self.main_content_frame, text="Vehicle Selection", padding=10)
        selection_frame.pack(fill=tk.X, padx=10, pady=10)

        ttk.Label(selection_frame, text="Select Vehicle:").pack(anchor=tk.W)
        
        vehicle_options = [f"{v.marca} {v.modelo} ({v.__class__.__name__})" 
                          for v in self.vehicles_list]
        
        self.vehicle_combo = ttk.Combobox(
            selection_frame,
            values=vehicle_options,
            state="readonly",
            width=40
        )
        self.vehicle_combo.set(vehicle_options[0])
        self.vehicle_combo.pack(fill=tk.X, pady=5)
        self.vehicle_combo.bind("<<ComboboxSelected>>", self.on_vehicle_changed)

        # ===== VEHICLE INFO FRAME =====
        info_frame = ttk.LabelFrame(self.main_content_frame, text="Vehicle Information", padding=10)
        info_frame.pack(fill=tk.X, padx=10, pady=5)

        self.info_label = tk.Label(
            info_frame,
            text="",
            font=("Arial", 11),
            bg="white",
            relief=tk.SUNKEN,
            padx=10,
            pady=10,
            anchor=tk.W,
            justify=tk.LEFT
        )
        self.info_label.pack(fill=tk.X, pady=5)

        # ===== SPEED DISPLAY FRAME =====
        speed_frame = ttk.LabelFrame(self.main_content_frame, text="Current Speed", padding=10)
        speed_frame.pack(fill=tk.X, padx=10, pady=5)

        self.speed_label = tk.Label(
            speed_frame,
            text="0 km/h",
            font=("Arial", 24, "bold"),
            fg="#27ae60",
            bg="white",
            relief=tk.SUNKEN,
            padx=10,
            pady=15
        )
        self.speed_label.pack(fill=tk.X)

        # ===== ACCELERATION OPTIONS FRAME =====
        options_frame = ttk.LabelFrame(self.main_content_frame, text="Acceleration Options", padding=10)
        options_frame.pack(fill=tk.X, padx=10, pady=5)

        # Turbo option
        turbo_frame = tk.Frame(options_frame)
        turbo_frame.pack(fill=tk.X, pady=5)
        
        self.turbo_var = tk.BooleanVar()
        ttk.Checkbutton(
            turbo_frame,
            text="Enable Turbo Mode",
            variable=self.turbo_var
        ).pack(anchor=tk.W)

        # Terrain selection
        terrain_frame = tk.Frame(options_frame)
        terrain_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(terrain_frame, text="Terrain Type:").pack(anchor=tk.W)
        
        self.terrain_var = tk.StringVar(value="normal")
        terrain_options = [
            ("Normal Road", "normal"),
            ("Mountain", "montaña"),
            ("Race Track", "pista")
        ]
        
        for text, value in terrain_options:
            ttk.Radiobutton(
                terrain_frame,
                text=text,
                variable=self.terrain_var,
                value=value
            ).pack(anchor=tk.W, padx=20)

        # ===== CONTROL BUTTONS FRAME =====
        buttons_frame = tk.Frame(self.main_content_frame)
        buttons_frame.pack(fill=tk.X, padx=10, pady=10)

        ttk.Button(
            buttons_frame,
            text="Accelerate",
            command=self.accelerate_vehicle
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            buttons_frame,
            text="Stop",
            command=self.stop_vehicle
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            buttons_frame,
            text="Reset All",
            command=self.reset_all
        ).pack(side=tk.LEFT, padx=5)

        # ===== ACTION LOG FRAME =====
        log_frame = ttk.LabelFrame(self.main_content_frame, text="Action Log", padding=10)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            height=8,
            width=70,
            font=("Courier", 9),
            bg="#ecf0f1",
            relief=tk.SUNKEN
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)

        # Initial log message
        self.log_action("System initialized. Select a vehicle and test acceleration.")

    def on_vehicle_changed(self, event=None):
        """Handle vehicle selection change."""
        selected_index = self.vehicle_combo.current()
        self.current_vehicle = self.vehicles_list[selected_index]
        self.update_info_display()
        self.log_action(f">> Vehicle changed to {self.current_vehicle.marca} {self.current_vehicle.modelo}")

    def accelerate_vehicle(self):
        """Accelerate the current vehicle with selected options."""
        turbo = self.turbo_var.get()
        terrain = self.terrain_var.get()
        
        message = self.current_vehicle.acelerar(turbo=turbo, terreno=terrain)
        self.log_action(message)
        self.update_info_display()

    def stop_vehicle(self):
        """Stop the current vehicle."""
        message = self.current_vehicle.detener()
        self.log_action(message)
        self.update_info_display()

    def reset_all(self):
        """Reset all vehicles and the interface."""
        for vehicle in self.vehicles_list:
            vehicle.velocidad_actual = 0
        
        self.turbo_var.set(False)
        self.terrain_var.set("normal")
        self.update_info_display()
        self.log_action(">> All vehicles reset to initial state (0 km/h)")

    def update_info_display(self):
        """Update vehicle information and speed display."""
        info_text = self.current_vehicle.obtener_informacion()
        self.info_label.config(text=info_text)
        
        speed_text = f"{self.current_vehicle.velocidad_actual} km/h"
        self.speed_label.config(text=speed_text)

    def log_action(self, message):
        """
        Add a message to the action log.
        
        Args:
            message (str): The message to log
        """
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)  # Auto-scroll to bottom

    def run(self):
        """Start the GUI application."""
        self.root.mainloop()


# Demo function for testing (console version)
def prueba_vehiculos():
    """
    Demonstrate polymorphism by testing multiple vehicle types (console).
    All vehicles respond differently to the same method calls.
    """
    vehiculos = [
        AutoElectrico("Tesla", "Model 3"),
        Moto("Yamaha", "R6"),
        Camion("Volvo", "FH16")
    ]

    print("=" * 50)
    print("=== INTELLIGENT VEHICLES TEST SIMULATION ===")
    print("=" * 50)
    print()

    for v in vehiculos:
        print(f"\n--- Testing: {v.obtener_informacion()} ---")
        
        print("\n  Normal acceleration:")
        print(f"    {v.acelerar()}")
        
        print("\n  Turbo acceleration:")
        print(f"    {v.acelerar(turbo=True)}")
        
        print("\n  Mountain terrain:")
        print(f"    {v.acelerar(terreno='montaña')}")
        
        print("\n  Race track:")
        print(f"    {v.acelerar(turbo=True, terreno='pista')}")
        
        print(f"\n  Final state: {v.obtener_informacion()}")
        print(f"    {v.detener()}")
        print()


if __name__ == "__main__":
    # Launch GUI application
    root = tk.Tk()
    app = VehiclesGUI(root)
    app.run()
