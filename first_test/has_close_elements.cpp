#include <vector>
#include <cmath>

bool has_close_elements(const std::vector<float>& elements, float threshold) {
    // Size of the vector
    size_t size = elements.size();
    
    // If the vector has fewer than 2 elements, return false
    if (size < 2) {
        return false;
    }

    // Loop through each pair of elements in the vector
    for (size_t i = 0; i < size; ++i) {
        for (size_t j = i + 1; j < size; ++j) {
            // Calculate the absolute difference
            float difference = std::abs(elements[i] - elements[j]);
            // Check if the difference is less than or equal to the given threshold
            if (difference <= threshold) {
                return true; // Close elements found
            }
        }
    }

    // If no close elements were found, return false
    return false;
}