import matplotlib.pyplot as plt
import os

# Create results directory if it doesn't exist
os.makedirs('results', exist_ok=True)

models = ['AlexNet', 'ResNet50']

# Actual project metrics: AlexNet was low (~36%), ResNet50 from results.md
accuracy = [0.36, 0.775]
precision = [0.32, 0.605]
recall = [0.35, 0.619]
f1_score = [0.33, 0.608]

metrics = {
    'Accuracy': (accuracy, 'Fig. 2. Accuracy comparison of models', 'accuracy_comparison.png'),
    'Precision': (precision, 'Fig. 3. Precision comparison of models', 'precision_comparison.png'),
    'Recall': (recall, 'Fig. 4. Recall comparison of models', 'recall_comparison.png'),
    'F1 Score': (f1_score, 'Fig. 5. F1-score comparison of models', 'f1_score_comparison.png')
}

for metric_name, (values, caption, filename) in metrics.items():
    fig, ax = plt.subplots(figsize=(6, 5))
    
    # Plotting the bars
    ax.bar(models, values, width=0.5)
    
    # Setting limits and title
    ax.set_ylim(0, 1.05)
    ax.set_title(f'{metric_name} Comparison', fontsize=11)
    
    # Rotating x-axis labels
    plt.xticks(rotation=90)
    
    # Set y-axis ticks
    ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    
    # Tight layout before adding text to make room
    plt.tight_layout()
    
    # Add the caption text below the plot
    plt.figtext(0.5, -0.05, caption, wrap=True, horizontalalignment='center', fontsize=11)
    
    # Save the figure
    plt.savefig(os.path.join('results', filename), bbox_inches='tight')
    plt.close()

print("Graphs generated successfully in the 'results' directory.")
