"""
Matrix Transformations in Computer Graphics - Complete Demo Script
===================================================================

This script contains all the demonstration functions referenced in the PowerPoint presentation.
Run each function during your video presentation to show live transformations.

Requirements:
    pip install numpy matplotlib pillow scipy scikit-image

Usage:
    python matrix_transformations_demo.py
    
    Or import specific functions:
    from matrix_transformations_demo import demonstrate_rotation
    demonstrate_rotation()
"""

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from scipy import ndimage
from skimage import transform as tf
import warnings
warnings.filterwarnings('ignore')

# Set up plotting style
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 11

# Enable interactive mode so plots don't block execution
plt.ion()

def maximize_plot():
    """Maximize the current plot window."""
    try:
        figManager = plt.get_current_fig_manager()
        figManager.window.state('zoomed')  # Works on Windows
    except:
        try:
            figManager = plt.get_current_fig_manager()
            figManager.window.showMaximized()  # Alternative method
        except:
            pass  # If maximizing fails, just continue with default size

# ============================================================================
# DEMO 1: IMAGES AS MATRICES
# ============================================================================

def demonstrate_image_as_matrix():
    """
    Shows how images are represented as matrices of pixel values.
    Creates a simple image and displays its matrix representation.
    """
    print("=" * 70)
    print("DEMO 1: Images as Matrices")
    print("=" * 70)
    
    # Create a simple gradient image
    img = np.zeros((200, 300, 3), dtype=np.uint8)
    for i in range(200):
        for j in range(300):
            img[i, j] = [int(j/300*255), int(i/200*255), 128]
    
    # Convert to grayscale
    img_gray = np.mean(img, axis=2)
    
    # Display
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # Original image
    axes[0].imshow(img)
    axes[0].set_title('Original Image', fontsize=14, fontweight='bold')
    axes[0].axis('off')
    
    # Grayscale version
    axes[1].imshow(img_gray, cmap='gray')
    axes[1].set_title('Grayscale (Single Channel)', fontsize=14, fontweight='bold')
    axes[1].axis('off')
    
    # Zoom into a small section to show pixel values
    section = img_gray[90:100, 140:150]
    im = axes[2].imshow(section, cmap='gray', interpolation='nearest')
    axes[2].set_title('10×10 Pixel Matrix Values', fontsize=14, fontweight='bold')
    
    # Annotate with actual values
    for i in range(section.shape[0]):
        for j in range(section.shape[1]):
            axes[2].text(j, i, f'{int(section[i, j])}', 
                        ha="center", va="center", color="red", fontsize=8)
    
    plt.colorbar(im, ax=axes[2])
    plt.tight_layout()
    plt.savefig('demo1_image_as_matrix.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print(f"Image shape: {img.shape}")
    print(f"Grayscale shape: {img_gray.shape}")
    print(f"\nSample 5x5 matrix values:")
    print(img_gray[95:100, 145:150].astype(int))
    print("\n✓ Demo complete! Saved as 'demo1_image_as_matrix.png'\n")


# ============================================================================
# DEMO 2: MATRIX TRANSPOSE → IMAGE ROTATION
# ============================================================================

def demonstrate_transpose_operations():
    """
    Demonstrates how matrix transpose creates rotation effects.
    """
    print("=" * 70)
    print("DEMO 2: Matrix Transpose → Image Rotation")
    print("=" * 70)
    
    # Create a distinctive arrow/F-shaped image
    img = np.zeros((200, 300), dtype=np.uint8)
    img[50:150, 100:120] = 200  # Vertical bar
    img[60:80, 120:200] = 200   # Top horizontal
    img[110:130, 120:180] = 200 # Middle horizontal
    
    # Apply different transpose operations
    transposed = img.T
    rotated_90_ccw = np.rot90(img, k=1)
    rotated_90_cw = np.rot90(img, k=-1)
    rotated_180 = np.rot90(img, k=2)
    
    # Display
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    axes[0, 0].imshow(img, cmap='gray')
    axes[0, 0].set_title('Original Image', fontsize=12, fontweight='bold')
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(transposed, cmap='gray')
    axes[0, 1].set_title('Transpose (A^T)\nSwaps rows ↔ columns', fontsize=12, fontweight='bold')
    axes[0, 1].axis('off')
    
    axes[0, 2].imshow(rotated_90_cw, cmap='gray')
    axes[0, 2].set_title('90° Clockwise Rotation', fontsize=12, fontweight='bold')
    axes[0, 2].axis('off')
    
    axes[1, 0].imshow(rotated_90_ccw, cmap='gray')
    axes[1, 0].set_title('90° Counter-Clockwise', fontsize=12, fontweight='bold')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(rotated_180, cmap='gray')
    axes[1, 1].set_title('180° Rotation', fontsize=12, fontweight='bold')
    axes[1, 1].axis('off')
    
    # Show matrix operation explanation
    axes[1, 2].axis('off')
    axes[1, 2].text(0.5, 0.5, 
                   'Matrix Transpose:\nIf A[i,j] is original\nthen A^T[j,i] is transposed\n\n' +
                   'Swaps rows and columns\nAchieving rotation effect',
                   transform=axes[1, 2].transAxes,
                   fontsize=11, ha='center', va='center',
                   bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('demo2_transpose_rotation.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print(f"Original shape: {img.shape}")
    print(f"Transposed shape: {transposed.shape}")
    print("\n✓ Demo complete! Saved as 'demo2_transpose_rotation.png'\n")


# ============================================================================
# DEMO 3: SCALAR OPERATIONS → BRIGHTNESS & CONTRAST
# ============================================================================

def demonstrate_scalar_operations():
    """
    Demonstrates scalar multiplication (contrast) and addition (brightness).
    """
    print("=" * 70)
    print("DEMO 3: Scalar Operations → Brightness & Contrast")
    print("=" * 70)
    
    # Create a sample image with various intensities
    img = np.zeros((200, 300), dtype=np.float32)
    img[20:80, 20:80] = 50      # Dark square
    img[20:80, 120:180] = 150   # Medium square
    img[20:80, 220:280] = 250   # Bright square
    img[120:180, 70:230] = 100  # Gray rectangle
    
    # Normalize to 0-1 range
    img_normalized = img / 255.0
    
    # Brightness adjustment (addition)
    brighter = np.clip(img_normalized + 0.3, 0, 1)
    darker = np.clip(img_normalized - 0.3, 0, 1)
    
    # Contrast adjustment (scalar multiplication)
    high_contrast = np.clip(img_normalized * 1.5, 0, 1)
    low_contrast = np.clip(img_normalized * 0.5, 0, 1)
    
    # Combined
    enhanced = np.clip(img_normalized * 1.3 + 0.1, 0, 1)
    
    # Display
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    axes[0, 0].imshow(img_normalized, cmap='gray', vmin=0, vmax=1)
    axes[0, 0].set_title('Original', fontsize=12, fontweight='bold')
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(brighter, cmap='gray', vmin=0, vmax=1)
    axes[0, 1].set_title('Brighter (A + 0.3)\nMatrix Addition', fontsize=12, fontweight='bold')
    axes[0, 1].axis('off')
    
    axes[0, 2].imshow(darker, cmap='gray', vmin=0, vmax=1)
    axes[0, 2].set_title('Darker (A - 0.3)\nMatrix Subtraction', fontsize=12, fontweight='bold')
    axes[0, 2].axis('off')
    
    axes[1, 0].imshow(high_contrast, cmap='gray', vmin=0, vmax=1)
    axes[1, 0].set_title('High Contrast (1.5×A)\nScalar Multiplication', fontsize=12, fontweight='bold')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(low_contrast, cmap='gray', vmin=0, vmax=1)
    axes[1, 1].set_title('Low Contrast (0.5×A)\nScalar Multiplication', fontsize=12, fontweight='bold')
    axes[1, 1].axis('off')
    
    axes[1, 2].imshow(enhanced, cmap='gray', vmin=0, vmax=1)
    axes[1, 2].set_title('Enhanced (1.3×A + 0.1)\nCombined Operations', fontsize=12, fontweight='bold')
    axes[1, 2].axis('off')
    
    plt.tight_layout()
    plt.savefig('demo3_scalar_operations.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    # Show histograms
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    axes[0].hist(img_normalized.flatten(), bins=50, color='blue', alpha=0.7)
    axes[0].set_title('Original Histogram')
    axes[0].set_xlabel('Pixel Value')
    axes[0].set_ylabel('Frequency')
    
    axes[1].hist(brighter.flatten(), bins=50, color='green', alpha=0.7)
    axes[1].set_title('Brighter Histogram')
    axes[1].set_xlabel('Pixel Value')
    
    axes[2].hist(high_contrast.flatten(), bins=50, color='red', alpha=0.7)
    axes[2].set_title('High Contrast Histogram')
    axes[2].set_xlabel('Pixel Value')
    
    plt.tight_layout()
    plt.savefig('demo3_histograms.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print("\n✓ Demo complete! Saved as 'demo3_scalar_operations.png' and 'demo3_histograms.png'\n")


# ============================================================================
# DEMO 4: MATRIX SUBTRACTION → EDGE DETECTION
# ============================================================================

def demonstrate_edge_detection():
    """
    Uses matrix subtraction to detect edges in images.
    """
    print("=" * 70)
    print("DEMO 4: Matrix Subtraction → Edge Detection")
    print("=" * 70)
    
    # Create a simple scene with objects
    img = np.zeros((250, 350), dtype=np.float32)
    
    # Add some shapes
    img[50:150, 50:150] = 200    # Square
    img[80:180, 200:300] = 180   # Overlapping square
    img[170:220, 100:200] = 150  # Rectangle
    
    # Add some noise for realism
    img += np.random.normal(0, 5, img.shape)
    img = np.clip(img, 0, 255)
    
    # Create shifted versions
    shifted_right = np.roll(img, shift=1, axis=1)
    shifted_down = np.roll(img, shift=1, axis=0)
    
    # Edge detection using matrix subtraction
    horizontal_edges = np.abs(img - shifted_right)
    vertical_edges = np.abs(img - shifted_down)
    combined_edges = horizontal_edges + vertical_edges
    
    # Threshold for clarity
    edge_threshold = combined_edges > 30
    
    # Display
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    axes[0, 0].imshow(img, cmap='gray')
    axes[0, 0].set_title('Original Image', fontsize=12, fontweight='bold')
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(shifted_right, cmap='gray')
    axes[0, 1].set_title('Shifted Right (1 pixel)', fontsize=12, fontweight='bold')
    axes[0, 1].axis('off')
    
    axes[0, 2].imshow(horizontal_edges, cmap='hot')
    axes[0, 2].set_title('Horizontal Edges\n|Original - Shifted|', fontsize=12, fontweight='bold')
    axes[0, 2].axis('off')
    
    axes[1, 0].imshow(shifted_down, cmap='gray')
    axes[1, 0].set_title('Shifted Down (1 pixel)', fontsize=12, fontweight='bold')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(vertical_edges, cmap='hot')
    axes[1, 1].set_title('Vertical Edges\n|Original - Shifted|', fontsize=12, fontweight='bold')
    axes[1, 1].axis('off')
    
    axes[1, 2].imshow(edge_threshold, cmap='gray')
    axes[1, 2].set_title('Combined Edge Detection\n(Thresholded)', fontsize=12, fontweight='bold')
    axes[1, 2].axis('off')
    
    plt.tight_layout()
    plt.savefig('demo4_edge_detection.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print("Matrix Subtraction Application:")
    print("Edge detection finds where pixel values change rapidly")
    print("Original - Shifted = Difference (edges)")
    print("\n✓ Demo complete! Saved as 'demo4_edge_detection.png'\n")


# ============================================================================
# DEMO 5: SCALING TRANSFORMATION
# ============================================================================

def demonstrate_scaling():
    """
    Shows uniform and non-uniform scaling using scaling matrices.
    """
    print("=" * 70)
    print("DEMO 5: Scaling Transformation")
    print("=" * 70)
    
    # Create a simple square pattern
    square = np.zeros((150, 150), dtype=np.uint8)
    square[40:110, 40:110] = 200
    square[60:90, 60:90] = 100
    
    # Scaling matrices
    # Uniform scaling
    scaled_uniform = ndimage.zoom(square, 1.5, order=1)
    
    # Non-uniform scaling (stretch horizontally, compress vertically)
    scaled_non_uniform = ndimage.zoom(square, (0.7, 1.8), order=1)
    
    # Display
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    axes[0].imshow(square, cmap='gray')
    axes[0].set_title('Original Square', fontsize=12, fontweight='bold')
    axes[0].axis('off')
    axes[0].text(0.5, -0.1, 'Shape: 150×150', transform=axes[0].transAxes,
                ha='center', fontsize=10)
    
    axes[1].imshow(scaled_uniform, cmap='gray')
    axes[1].set_title('Uniform Scaling (1.5×)\nMatrix: [[1.5, 0], [0, 1.5]]', 
                     fontsize=12, fontweight='bold')
    axes[1].axis('off')
    axes[1].text(0.5, -0.1, f'Shape: {scaled_uniform.shape[0]}×{scaled_uniform.shape[1]}',
                transform=axes[1].transAxes, ha='center', fontsize=10)
    
    axes[2].imshow(scaled_non_uniform, cmap='gray')
    axes[2].set_title('Non-uniform Scaling\nMatrix: [[1.8, 0], [0, 0.7]]', 
                     fontsize=12, fontweight='bold')
    axes[2].axis('off')
    axes[2].text(0.5, -0.1, f'Shape: {scaled_non_uniform.shape[0]}×{scaled_non_uniform.shape[1]}',
                transform=axes[2].transAxes, ha='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('demo5_scaling.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print("Scaling Matrix:")
    print("S = [[sx,  0 ]")
    print("     [ 0,  sy]]")
    print("\nUniform: sx = sy (proportional)")
    print("Non-uniform: sx ≠ sy (distorted)")
    print("\n✓ Demo complete! Saved as 'demo5_scaling.png'\n")


# ============================================================================
# DEMO 6: ROTATION TRANSFORMATION
# ============================================================================

def demonstrate_rotation():
    """
    Demonstrates rotation using rotation matrices at different angles.
    """
    print("=" * 70)
    print("DEMO 6: Rotation Transformation")
    print("=" * 70)
    
    # Create an arrow shape
    img = np.zeros((200, 300), dtype=np.uint8)
    img[80:120, 100:200] = 200  # Horizontal bar
    img[60:140, 180:220] = 200  # Arrow head
    img[60:100, 220:240] = 200  # Top point
    img[100:140, 220:240] = 200 # Bottom point
    
    # Rotate at different angles
    angles = [0, 45, 90, 135, 180, 225, 270, 315]
    
    fig, axes = plt.subplots(2, 4, figsize=(16, 8))
    axes = axes.flatten()
    
    for idx, angle in enumerate(angles):
        rotated = ndimage.rotate(img, angle, reshape=False, cval=0)
        axes[idx].imshow(rotated, cmap='gray')
        
        # Calculate matrix values
        theta = np.radians(angle)
        cos_t = np.cos(theta)
        sin_t = np.sin(theta)
        
        axes[idx].set_title(f'{angle}° Rotation\n' +
                           f'[[{cos_t:.2f}, {-sin_t:.2f}],\n [{sin_t:.2f}, {cos_t:.2f}]]',
                           fontsize=9, fontweight='bold')
        axes[idx].axis('off')
    
    plt.suptitle('Rotation Matrix: R(θ) = [[cos θ, -sin θ], [sin θ, cos θ]]',
                fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig('demo6_rotation.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print("Rotation Matrix preserves:")
    print("  ✓ Distance from origin")
    print("  ✓ Shape and size")
    print("  ✓ Area (determinant = 1)")
    print("\n✓ Demo complete! Saved as 'demo6_rotation.png'\n")


# ============================================================================
# DEMO 7: SHEAR TRANSFORMATION
# ============================================================================

def demonstrate_shearing():
    """
    Demonstrates horizontal and vertical shear transformations.
    """
    print("=" * 70)
    print("DEMO 7: Shear Transformation")
    print("=" * 70)
    
    # Create a rectangle
    img = np.zeros((200, 300), dtype=np.uint8)
    img[60:140, 100:200] = 200
    img[80:120, 120:180] = 100  # Inner rectangle
    
    # Horizontal shear
    tform_h = tf.AffineTransform(shear=0.4)
    sheared_h = tf.warp(img, tform_h.inverse, cval=0) * 255
    
    # Vertical shear
    tform_v = tf.AffineTransform(shear=-0.4)
    tform_v_matrix = np.array([[1, 0, 0],
                                [-0.4, 1, 0],
                                [0, 0, 1]])
    sheared_v = tf.warp(img, tform_v.inverse, cval=0) * 255
    
    # Display
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    axes[0].imshow(img, cmap='gray')
    axes[0].set_title('Original Rectangle', fontsize=12, fontweight='bold')
    axes[0].axis('off')
    
    axes[1].imshow(sheared_h, cmap='gray')
    axes[1].set_title('Horizontal Shear (k=0.4)\nMatrix: [[1, 0.4], [0, 1]]',
                     fontsize=12, fontweight='bold')
    axes[1].axis('off')
    
    axes[2].imshow(sheared_v, cmap='gray')
    axes[2].set_title('Vertical Shear (k=-0.4)\nMatrix: [[1, 0], [-0.4, 1]]',
                     fontsize=12, fontweight='bold')
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.savefig('demo7_shearing.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print("Shear properties:")
    print("  ✓ Preserves area")
    print("  ✓ Changes angles")
    print("  ✓ Creates italic/slanted effect")
    print("\n✓ Demo complete! Saved as 'demo7_shearing.png'\n")


# ============================================================================
# DEMO 8: FLIP OPERATIONS
# ============================================================================

def demonstrate_flip_operations():
    """
    Demonstrates reflection/flip operations.
    """
    print("=" * 70)
    print("DEMO 8: Reflection (Flip) Operations")
    print("=" * 70)
    
    # Create an asymmetric F-shaped image
    img = np.zeros((200, 300), dtype=np.uint8)
    img[40:160, 80:110] = 200    # Vertical bar
    img[50:80, 110:220] = 200    # Top horizontal
    img[105:135, 110:190] = 200  # Middle horizontal
    
    # Flip operations
    flip_horizontal = np.fliplr(img)
    flip_vertical = np.flipud(img)
    flip_both = np.flipud(np.fliplr(img))
    
    # Display
    fig, axes = plt.subplots(2, 2, figsize=(12, 12))
    
    axes[0, 0].imshow(img, cmap='gray')
    axes[0, 0].set_title('Original', fontsize=14, fontweight='bold')
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(flip_horizontal, cmap='gray')
    axes[0, 1].set_title('Horizontal Flip (Left ↔ Right)\nMatrix: [[-1, 0], [0, 1]]',
                        fontsize=14, fontweight='bold')
    axes[0, 1].axis('off')
    
    axes[1, 0].imshow(flip_vertical, cmap='gray')
    axes[1, 0].set_title('Vertical Flip (Up ↔ Down)\nMatrix: [[1, 0], [0, -1]]',
                        fontsize=14, fontweight='bold')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(flip_both, cmap='gray')
    axes[1, 1].set_title('Both Flips (180° Rotation)\nMatrix: [[-1, 0], [0, -1]]',
                        fontsize=14, fontweight='bold')
    axes[1, 1].axis('off')
    
    plt.tight_layout()
    plt.savefig('demo8_flip_operations.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print("Reflection matrices multiply by -1:")
    print("  • Horizontal: Flip x-coordinate")
    print("  • Vertical: Flip y-coordinate")
    print("  • Both: Flip both (180° rotation)")
    print("\n✓ Demo complete! Saved as 'demo8_flip_operations.png'\n")


# ============================================================================
# DEMO 9: COMPOSITE TRANSFORMATIONS
# ============================================================================

def demonstrate_composite():
    """
    Shows step-by-step composite transformation: Scale → Rotate → Translate
    """
    print("=" * 70)
    print("DEMO 9: Composite Transformations")
    print("=" * 70)
    
    # Create a simple shape
    img = np.zeros((150, 150), dtype=np.uint8)
    img[50:100, 50:100] = 200
    img[65:85, 65:85] = 100
    
    # Step 1: Scale
    scaled = ndimage.zoom(img, 1.3, order=1)
    
    # Step 2: Rotate
    rotated = ndimage.rotate(scaled, 35, reshape=False, cval=0)
    
    # Step 3: Translate (pad and shift)
    h, w = rotated.shape
    translated = np.zeros((h + 50, w + 50), dtype=np.uint8)
    translated[40:40+h, 30:30+w] = rotated
    
    # All at once
    final = ndimage.zoom(img, 1.3, order=1)
    final = ndimage.rotate(final, 35, reshape=False, cval=0)
    final_padded = np.zeros((final.shape[0] + 50, final.shape[1] + 50), dtype=np.uint8)
    final_padded[40:40+final.shape[0], 30:30+final.shape[1]] = final
    
    # Display
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    # Pad original for consistent size
    img_padded = np.zeros_like(translated)
    img_padded[:img.shape[0], :img.shape[1]] = img
    
    axes[0, 0].imshow(img_padded, cmap='gray')
    axes[0, 0].set_title('1. Original', fontsize=12, fontweight='bold')
    axes[0, 0].axis('off')
    
    scaled_padded = np.zeros_like(translated)
    scaled_padded[:scaled.shape[0], :scaled.shape[1]] = scaled
    axes[0, 1].imshow(scaled_padded, cmap='gray')
    axes[0, 1].set_title('2. After Scaling (1.3×)', fontsize=12, fontweight='bold')
    axes[0, 1].axis('off')
    
    rotated_padded = np.zeros_like(translated)
    rotated_padded[:rotated.shape[0], :rotated.shape[1]] = rotated
    axes[0, 2].imshow(rotated_padded, cmap='gray')
    axes[0, 2].set_title('3. After Rotation (35°)', fontsize=12, fontweight='bold')
    axes[0, 2].axis('off')
    
    axes[1, 0].imshow(translated, cmap='gray')
    axes[1, 0].set_title('4. After Translation', fontsize=12, fontweight='bold')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(final_padded, cmap='gray')
    axes[1, 1].set_title('5. Composite Transform\n(All at once)', fontsize=12, fontweight='bold')
    axes[1, 1].axis('off')
    
    axes[1, 2].axis('off')
    axes[1, 2].text(0.5, 0.5,
                   'Matrix Multiplication:\n\n' +
                   'Final = T × R × S\n\n' +
                   'Order matters!\n' +
                   'R × S ≠ S × R',
                   transform=axes[1, 2].transAxes,
                   fontsize=12, ha='center', va='center',
                   bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8),
                   family='monospace')
    
    plt.suptitle('Composite Transformation: Scale → Rotate → Translate',
                fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('demo9_composite.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print("Composite transformation combines:")
    print("  1. Scale matrix (1.3×)")
    print("  2. Rotation matrix (35°)")
    print("  3. Translation (shift 30, 40)")
    print("\nFinal = Translate × Rotate × Scale × Original")
    print("\n✓ Demo complete! Saved as 'demo9_composite.png'\n")


# ============================================================================
# DEMO 10: COMPLETE PIPELINE
# ============================================================================

def complete_image_processing_pipeline():
    """
    Demonstrates a complete image processing pipeline using all operations.
    """
    print("=" * 70)
    print("DEMO 10: Complete Image Processing Pipeline")
    print("=" * 70)
    
    # Create a sample image
    img = np.zeros((200, 300), dtype=np.float32)
    img[40:160, 60:240] = 120
    img[70:130, 100:200] = 180
    img[90:110, 130:170] = 220
    
    # Add some texture
    img += np.random.normal(0, 10, img.shape)
    img = np.clip(img, 0, 255) / 255.0
    
    # Step 1: Increase contrast (scalar multiplication)
    step1 = np.clip(img * 1.4, 0, 1)
    
    # Step 2: Adjust brightness (matrix addition)
    step2 = np.clip(step1 + 0.05, 0, 1)
    
    # Step 3: Rotate (matrix transformation)
    step3 = ndimage.rotate(step2, -5, reshape=False, cval=1)
    
    # Step 4: Edge enhancement (matrix subtraction)
    shifted = np.roll(step3, shift=1, axis=1)
    edges = np.abs(step3 - shifted)
    step4 = np.clip(step3 + edges * 0.3, 0, 1)
    
    # Display pipeline
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    titles = ['1. Original', '2. Contrast (×1.4)', '3. Brightness (+0.05)',
              '4. Rotate (-5°)', '5. Edge Enhanced', '6. Final Result']
    images = [img, step1, step2, step3, step4, step4]
    operations = ['—', 'Scalar Mult.', 'Matrix Add.',
                  'Matrix Mult.', 'Matrix Sub.', 'Complete']
    
    for idx, (ax, image, title, op) in enumerate(zip(axes.flat, images, titles, operations)):
        ax.imshow(image, cmap='gray', vmin=0, vmax=1)
        ax.set_title(f'{title}\n{op}', fontsize=11, fontweight='bold')
        ax.axis('off')
    
    plt.suptitle('Complete Image Processing Pipeline Using Matrix Operations',
                fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig('demo10_complete_pipeline.png', dpi=150, bbox_inches='tight')
    plt.show()
    maximize_plot()
    
    print("Pipeline Operations:")
    print("  1. Scalar multiplication → Contrast")
    print("  2. Matrix addition → Brightness")
    print("  3. Matrix multiplication → Rotation")
    print("  4. Matrix subtraction → Edge detection")
    print("\nAll fundamental matrix operations from Linear Algebra!")
    print("\n✓ Demo complete! Saved as 'demo10_complete_pipeline.png'\n")


# ============================================================================
# MAIN FUNCTION - RUN ALL DEMOS
# ============================================================================

def run_all_demos():
    """
    Runs all demonstration functions in sequence.
    """
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + " " * 10 + "MATRIX TRANSFORMATIONS IN COMPUTER GRAPHICS" + " " * 15 + "║")
    print("║" + " " * 20 + "Complete Demo Suite" + " " * 29 + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "=" * 68 + "╝")
    print("\n")
    
    demos = [
        ("Images as Matrices", demonstrate_image_as_matrix),
        ("Matrix Transpose", demonstrate_transpose_operations),
        ("Scalar Operations", demonstrate_scalar_operations),
        ("Edge Detection", demonstrate_edge_detection),
        ("Scaling", demonstrate_scaling),
        ("Rotation", demonstrate_rotation),
        ("Shearing", demonstrate_shearing),
        ("Flip Operations", demonstrate_flip_operations),
        ("Composite Transformations", demonstrate_composite),
        ("Complete Pipeline", complete_image_processing_pipeline)
    ]
    
    for i, (name, func) in enumerate(demos, 1):
        print(f"\n{'='*70}")
        print(f"Running Demo {i}/10: {name}")
        print(f"{'='*70}\n")
        func()
        input("Press Enter to continue to next demo...")
    
    print("\n" + "=" * 70)
    print("✓ ALL DEMOS COMPLETE!")
    print("=" * 70)
    print("\nGenerated files:")
    print("  • demo1_image_as_matrix.png")
    print("  • demo2_transpose_rotation.png")
    print("  • demo3_scalar_operations.png")
    print("  • demo3_histograms.png")
    print("  • demo4_edge_detection.png")
    print("  • demo5_scaling.png")
    print("  • demo6_rotation.png")
    print("  • demo7_shearing.png")
    print("  • demo8_flip_operations.png")
    print("  • demo9_composite.png")
    print("  • demo10_complete_pipeline.png")
    print("\n" + "=" * 70 + "\n")


def interactive_demo_menu():
    """
    Interactive menu that allows you to run demos one by one during your presentation.
    After each demo, you can choose to run another or exit.
    """
    demos = {
        1: ("Images as Matrices", demonstrate_image_as_matrix),
        2: ("Matrix Transpose", demonstrate_transpose_operations),
        3: ("Scalar Operations", demonstrate_scalar_operations),
        4: ("Edge Detection", demonstrate_edge_detection),
        5: ("Scaling", demonstrate_scaling),
        6: ("Rotation", demonstrate_rotation),
        7: ("Shearing", demonstrate_shearing),
        8: ("Flip Operations", demonstrate_flip_operations),
        9: ("Composite Transformations", demonstrate_composite),
        10: ("Complete Pipeline", complete_image_processing_pipeline)
    }
    
    while True:
        print("\n" + "=" * 70)
        print("MATRIX TRANSFORMATIONS - DEMO MENU")
        print("=" * 70)
        print("\nAvailable Demonstrations:")
        print()
        for num, (name, _) in demos.items():
            print(f"  {num:2d}. {name}")
        print(f"  {0:2d}. EXIT")
        print()
        
        try:
            choice = input("Enter demo number (or 0 to exit): ").strip()
            choice = int(choice)
            
            if choice == 0:
                print("\n✓ Exiting demo script. Goodbye!")
                plt.close('all')  # Clean up on exit
                break
            elif choice in demos:
                plt.close('all')  # Close previous demo plots before starting new one
                name, func = demos[choice]
                print("\n" + "=" * 70)
                print(f"RUNNING: {name}")
                print("=" * 70 + "\n")
                func()
                print("\n" + "=" * 70)
                print(f"✓ {name} completed!")
                print("=" * 70)
                input("\nPress ENTER to return to menu (plot window stays open)...")
            else:
                print(f"\n❌ Invalid choice! Please enter a number between 0-10.")
        except ValueError:
            print("\n❌ Invalid input! Please enter a number.")
        except KeyboardInterrupt:
            print("\n\n✓ Exiting demo script. Goodbye!")
            break


if __name__ == "__main__":
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + " " * 10 + "MATRIX TRANSFORMATIONS IN COMPUTER GRAPHICS" + " " * 15 + "║")
    print("║" + " " * 24 + "Demo Script" + " " * 33 + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "=" * 68 + "╝")
    
    print("\n📌 INSTRUCTIONS:")
    print("   • This script runs alongside your PowerPoint presentation")
    print("   • When you reach a 🖼️ PYTHON DEMO slide, come to this window")
    print("   • Enter the demo number matching your slide")
    print("   • Watch the visualization, then press ENTER to return to menu")
    print("   • Go back to PowerPoint and continue")
    print()
    
    input("Press ENTER to start...")
    
    interactive_demo_menu()
