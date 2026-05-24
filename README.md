# Fatigue Crack Growth Analysis using Paris Law and FEM

## ?? Overview

This project presents a fatigue crack growth analysis of a center-cracked aluminum plate subjected to cyclic tensile loading.

The study integrates:

- Finite Element Method (FEM) for stress field validation
- Analytical fracture mechanics for stress intensity factor calculation
- Paris Law for fatigue crack propagation and life estimation

The objective is to demonstrate the combined use of numerical simulation and analytical modeling in structural engineering applications.

---

## ?? Problem Description

A rectangular plate with a central crack is analyzed under cyclic loading conditions.

### Geometry

- Width (W): 100 mm  
- Height (H): 200 mm  
- Thickness (t): 2 mm  
- Initial crack length: 2a = 4 mm (a = 2 mm)

### Loading

- Maximum stress: 100 MPa  
- Minimum stress: 10 MPa  
- Load ratio: R = 0.1  

---

## ?? Material Properties

Material: Aluminum 2024-T3

- Young’s Modulus: 73 GPa  
- Poisson’s Ratio: 0.33  
- Fracture Toughness (KIC): 30 MPavm  

### Paris Law Parameters

- C = 3 × 10?¹¹  
- m = 3  

---

## ?? Methodology

### 1. Finite Element Analysis (FEM)

The FEM model was developed in HyperWorks to:

- Validate stress distribution  
- Identify stress concentration near the crack tip  
- Confirm correct load application  

#### Key Results

- Uniform stress away from crack (~100 MPa)  
- Stress concentration at crack tip (~156 MPa)  
- Load ratio consistency:  
  - smax / smin ˜ 10 ? R ˜ 0.1  

---

### 2. Stress Intensity Factor (Analytical)

The stress intensity factor range was calculated using:

?K = Y · ?s · v(pa)

Where:

- Y = vsec(pa/W)  
- ?s = smax - smin  

For the initial crack:

- ?K ˜ 7.14 MPavm  

---

### 3. Fatigue Crack Growth (Paris Law)

Crack growth is governed by:

da/dN = C (?K)^m

The crack growth was numerically integrated from:

- Initial crack size: a0 = 2 mm  
- Until failure condition: Kmax = KIC  

---

## ?? Results

- Initial ?K ˜ 7.14 MPavm  
- Critical crack size:  
  - ac ˜ 22 mm  
- Estimated fatigue life:  
  - N ˜ 244,000 cycles  

### Observations

- Slow crack growth in early stages  
- Accelerated propagation near failure  
- Nonlinear crack growth behavior  

---

## ?? Outputs

The Python model generates:

- Crack growth curve (a vs N)  
- Paris Law curve (da/dN vs ?K)  
- Stress intensity factor evolution  
- Fatigue life estimation  

---

## ?? FEM vs Analytical Approach

| Aspect | FEM | Analytical |
|------|------|-----------|
| Stress distribution | ? | ? |
| Stress concentration | ? | ? |
| Stress intensity factor (?K) | ? | ? |
| Crack growth prediction | ? | ? |

### Key Insight

FEM validates the physical behavior of the structure, while analytical fracture mechanics enables fatigue life prediction.

---


---

## ?? How to Run

Install dependencies:


bash
pip install numpy matplotlib

Run the script:

python paris_law_crack_growth.py

?? Engineering Insights
Crack propagation is governed by stress intensity factor, not nominal stress
FEM confirms stress concentration but does not directly predict crack growth without fracture modeling
Paris Law provides a practical and widely used fatigue life estimation method
Combining FEM and analytical methods leads to robust engineering analysis

?? References
Anderson, T. L. – Fracture Mechanics: Fundamentals and Applications
Dowling, N. E. – Mechanical Behavior of Materials
ASTM E647 – Fatigue Crack Growth Rate Testing
?? Author

This project was developed as part of a structural engineering portfolio, combining aerospace engineering concepts with computational analysis.