#include <vector>
#include <cmath>

// Function to check if there are any two elements in the list that are within a given threshold
bool has_close_elements(const std::vector<float>& elements, float threshold) {
    // Size of the elements vector
    size_t size = elements.size();

    // If there are fewer than 2 elements, we can't have close elements
    if (size < 2) {
        return false;
    }

    // Check each pair of elements
    for (size_t i = 0; i < size - 1; ++i) {
        // Compare the current element with the next elements
        for (size_t j = i + 1; j < size; ++j) {
            // Calculate the difference between the two elements
            float difference = fabs(elements[i] - elements[j]);
            
            // If the difference is less than or equal to the threshold, return true
            if (difference <= threshold) {
                return true;
            }
        }
    }

    // No close elements found
    return false;
}