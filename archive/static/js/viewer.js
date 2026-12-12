document.addEventListener('focusin', (event) => {
  const focusedDiv = event.target.closest('div');
  
  if (focusedDiv) {
    focusedDiv.scrollIntoView({
      behavior: 'smooth', // Smooth scrolling animation
      block: 'center',    // Aligns vertically in the center of the viewport
      inline: 'center'    // Aligns horizontally in the center (if scrollable)
    });
  }
});