# Intelligent Vehicles System

## Overview
A comprehensive Python project demonstrating **inheritance**, **polymorphism**, and **method overloading** through an interactive vehicle simulation system. The project includes both a command-line demo and a fully-featured graphical user interface built with Tkinter.

## Language
- **Python 3.7+**
- **GUI Framework:** Tkinter (standard library)
- **All interfaces in English**

## Project Structure

```
c:\Users\nacel\OneDrive\Desktop\web\
├── vehicles.py           # Core vehicle classes and logic
├── vehicles_gui.py       # Interactive graphical interface
└── README.md            # This file
```

## Files Description

### `vehicles.py`
Contains the complete object-oriented design with:

**Base Class: `Vehiculo`**
- Attributes: `marca`, `modelo`, `velocidad_actual`
- Methods: `acelerar()`, `detener()`, `obtener_informacion()`

**Specialized Classes (Inheritance):**
1. **AutoElectrico** - Smooth, progressive acceleration (Tesla Model 3)
2. **Moto** - Quick acceleration with high terrain sensitivity (Yamaha R6)
3. **Camion** - Slow acceleration due to weight (Volvo FH16)

**Key Features:**
- Complete docstrings for all classes and methods
- Method overloading through optional parameters:
  - `acelerar()` - Basic acceleration
  - `acelerar(turbo=True)` - With turbo boost
  - `acelerar(turbo=True, terreno="pista")` - With terrain modifier
- Polymorphic `detener()` implementations
- Terrain system: "normal", "montaña" (mountain), "pista" (race track)

### `vehicles_gui.py`
Interactive Tkinter application featuring:

**GUI Components:**
- Vehicle selection dropdown
- Real-time vehicle information display
- Large speed indicator
- Turbo mode toggle checkbox
- Terrain type radio buttons (Normal, Mountain, Race Track)
- Control buttons: Accelerate, Stop, Reset All
- Action log for monitoring all operations

**Features:**
- Live speed updates
- Comprehensive action logging
- Modern interface design
- Easy vehicle switching

## How to Run

### Option 1: Command-Line Demo
Shows polymorphism with multiple vehicle tests:

```bash
python vehicles.py
```

### Option 2: Interactive GUI Application
Launch the graphical interface:

```bash
python vehicles_gui.py
```

## Usage Examples

### In GUI:
1. Select a vehicle from the dropdown (Tesla, Yamaha, or Volvo)
2. Check "Enable Turbo Mode" for extra acceleration
3. Select terrain type: Normal, Mountain, or Race Track
4. Click "Accelerate" to start driving
5. Click "Stop" to stop the vehicle
6. Watch the speed update in real-time
7. View all actions in the action log

### In Command-Line:
The script automatically tests all three vehicles with different acceleration modes:
- Normal acceleration
- Turbo acceleration
- Mountain terrain
- Race track with turbo

## Learning Objectives Met

✅ **Inheritance**: All vehicle types inherit from `Vehiculo` base class  
✅ **Polymorphism**: Each vehicle implements `acelerar()` and `detener()` differently  
✅ **Method Overloading**: `acelerar()` accepts 0-2 optional parameters  
✅ **Encapsulation**: Proper use of class attributes and methods  
✅ **GUI Implementation**: Full Tkinter interface with English labels  
✅ **Code Documentation**: Comprehensive docstrings throughout  

## Terrain Effects

Different vehicles respond differently to terrain:

| Vehicle | Normal | Mountain | Race Track |
|---------|--------|----------|-----------|
| Tesla (Electric) | +8 | +6 | +11 |
| Yamaha (Motorcycle) | +15 | +10 | +23 |
| Volvo (Truck) | +5 | +3 | +7 |

(Values shown are base acceleration with turbo enabled)

## Technical Highlights

- **OOP Design**: Clean class hierarchy with proper inheritance
- **Python Best Practices**: Type hints in docstrings, PEP 8 compliance
- **GUI Design**: Responsive interface with real-time updates
- **Extensibility**: Easy to add new vehicle types without modifying existing code
- **Error Handling**: Graceful application initialization and management

## Future Enhancements

Potential extensions to the system:
- Fuel/battery consumption tracking
- Detailed statistics and graphs
- Multi-vehicle race simulation
- Weather system affecting terrain
- Custom vehicle creation interface
- Save/load vehicle states

## Author
Programming Course - Phase 3  
Intelligent Vehicles System Project

## Requirements
- Python 3.7 or higher
- tkinter (included with Python standard library)
