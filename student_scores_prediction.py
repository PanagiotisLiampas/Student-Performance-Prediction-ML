# Παναγιώτης Λιάμπας 2122144
# https://www.slingacademy.com/article/student-scores-sample-data-csv-json-xlsx-xml/#student-scoresxlsx

import pandas as pd # Εισαγωγή της βιβλιοθήκης pandas για την επεξεργασία δεδομένων
from sklearn.cluster import KMeans # Εισαγωγή της συνάρτησης KMeans από τη βιβλιοθήκη sklearn για την ομαδοποίηση
from sklearn.metrics.pairwise import euclidean_distances #Εισαγωγή της βιβλιοθήκης euclidean_distances για την εύρεση των αποστάσεων βαθμολογίας με τον νέο φοιτητή
import matplotlib.pyplot as plt # Εισαγωγή της βιβλιοθήκης matplotlib για τη δημιουργία γραφημάτων
import seaborn as sns # Εισαγωγή της βιβλιοθήκης seaborn για τη βελτίωση των γραφημάτων
import tkinter as tk # Εισαγωγή της βιβλιοθήκης tkinter για τη δημιουργία γραφικής διεπαφής
from tkinter import simpledialog, messagebox # Εισαγωγή των συναρτήσεων simpledialog και messagebox από τη βιβλιοθήκη tkinter

# Φόρτωση του συνόλου δεδομένων
file_path = r"C:\Users\liamp\OneDrive\Υπολογιστής\student-scores.xlsx"
data = pd.read_excel(file_path)

# Προβολή των πρώτων γραμμών του συνόλου δεδομένων για επιβεβαίωση της φόρτωσης
print("Προεπισκόπηση συνόλου δεδομένων:")
print(data.head())

# Ζήτηση από τον χρήστη του αριθμού των ομάδων για την ομαδοποίηση
num_clusters = int(input("Εισάγετε τον αριθμό των ομάδων: "))

# Επιλογή των στηλών με τις επιδόσεις
scores = data[['math_score', 'history_score', 'physics_score', 'chemistry_score', 'biology_score', 'english_score', 'geography_score']]

# Εκτέλεση KMeans clustering για την ομαδοποίηση των φοιτητών
kmeans = KMeans(n_clusters=num_clusters)
# Δημιουργεί ένα αντικείμενο KMeans από τη βιβλιοθήκη scikit-learn. Το n_clusters καθορίζει τον αριθμό των ομάδων (clusters) που θα δημιουργηθούν, 
# και αυτός ο αριθμός έχει δοθεί από τον χρήστη.
data['Cluster'] = kmeans.fit_predict(scores)
# Εκτελεί την ομαδοποίηση (clustering) χρησιμοποιώντας τις επιδόσεις των φοιτητών (scores). Η μέθοδος fit_predict εκπαιδεύει το μοντέλο KMeans στα δεδομένα 
# και επιστρέφει τις ετικέτες των ομάδων για κάθε δείγμα. Αυτές οι ετικέτες αποθηκεύονται στη νέα στήλη Cluster του DataFrame data.

# Προβολή στατιστικής πληροφορίας για κάθε ομάδα
print("\nΣτατιστική πληροφορία για κάθε ομάδα:")
print(data.groupby('Cluster').describe())
# Ομαδοποιεί τα δεδομένα κατά την στήλη Cluster και υπολογίζει στατιστικές πληροφορίες για κάθε ομάδα, όπως μέσους όρους κ.λπ.
# Η μέθοδος describe παρέχει μια περιεκτική περίληψη των στατιστικών για κάθε ομάδα.

# Σχεδίαση των ομάδων σε pair plot για όλες τις επιδόσεις
sns.pairplot(data, hue='Cluster', vars=['math_score', 'history_score', 'physics_score', 'chemistry_score', 'biology_score', 'english_score', 'geography_score'], palette='viridis')
# Χρήση της συνάρτηση pairplot από τη βιβλιοθήκη seaborn για να δημιουργήσει ένα pair plot.
plt.suptitle('Ομαδοποίηση Επιδόσεων Φοιτητών', y=1.02) 
# Προσθέτει έναν υπέρτιτλο (suptitle) στο γράφημα με το κείμενο ‘Ομαδοποίηση Επιδόσεων Φοιτητών’.
plt.show()
# Εμφανίζει το γράφημα

def add_student(): # Συνάρτηση με το όνομα add_student που θα χρησιμοποιηθεί για την προσθήκη νέου φοιτητή και την εύρεση των πιο κοντινών φοιτητών.
    root = tk.Tk() # Δημιουργείτε το κύριο παράθυρο της γραφικής διεπαφής χρησιμοποιώντας τη βιβλιοθήκη tkinter.
    root.withdraw() # Αποκρύπτει το κύριο παράθυρο για να μην εμφανίζεται στην οθόνη.

    while True: # Χρήση της while για να μπορούμε να προσθέτουμε όσους φοιτητές επιθυμεί ο χρήστης
        # Ζήτηση των στοιχείων του νέου φοιτητή από τον χρήστη
        student_id = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "ID Φοιτητή:")
        first_name = simpledialog.askstring("Εισαγωγή Νέου Φοιτητή", "Όνομα:")
        last_name = simpledialog.askstring("Εισαγωγή Νέου Φοιτητή", "Επώνυμο:")
        email = simpledialog.askstring("Εισαγωγή Νέου Φοιτητή", "Email:")
        gender = simpledialog.askstring("Εισαγωγή Νέου Φοιτητή", "Φύλο:")
        part_time_job = simpledialog.askstring("Εισαγωγή Νέου Φοιτητή", "Μερική Απασχόληση:")
        absence_days = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Ημέρες Απουσίας:")
        extracurricular_activities = simpledialog.askstring("Εισαγωγή Νέου Φοιτητή", "Εξωσχολικές Δραστηριότητες:")
        weekly_self_study_hours = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Ώρες Αυτομελέτης την Εβδομάδα:")
        career_aspiration = simpledialog.askstring("Εισαγωγή Νέου Φοιτητή", "Επαγγελματική Φιλοδοξία:")
        math_score = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Επίδοση στα Μαθηματικά:")
        history_score = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Επίδοση στην Ιστορία:")
        physics_score = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Επίδοση στη Φυσική:")
        chemistry_score = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Επίδοση στη Χημεία:")
        biology_score = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Επίδοση στη Βιολογία:")
        english_score = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Επίδοση στα Αγγλικά:")
        geography_score = simpledialog.askinteger("Εισαγωγή Νέου Φοιτητή", "Επίδοση στη Γεωγραφία:")

        new_student = pd.DataFrame({ # Δημιουργεί ένα νέο DataFrame με το όνομα new_student χρησιμοποιώντας τη βιβλιοθήκη pandas. Το DataFrame θα περιέχει τα στοιχεία του νέου φοιτητή που εισήγαγε ο χρήστης.
            'id': [student_id],
            'first_name': [first_name],
            'last_name': [last_name],
            'email': [email],
            'gender': [gender],
            'part_time_job': [part_time_job],
            'absence_days': [absence_days],
            'extracurricular_activities': [extracurricular_activities],
            'weekly_self_study_hours': [weekly_self_study_hours],
            'career_aspiration': [career_aspiration],
            'math_score': [math_score],
            'history_score': [history_score],
            'physics_score': [physics_score],
            'chemistry_score': [chemistry_score],
            'biology_score': [biology_score],
            'english_score': [english_score],
            'geography_score': [geography_score]
        })
        
        # Προσδιορισμός της ομάδας του νέου φοιτητή με βάση τις επιδόσεις του
        new_student['Cluster'] = kmeans.predict(new_student[['math_score', 'history_score', 'physics_score', 'chemistry_score', 'biology_score', 'english_score', 'geography_score']])
        # Χρησιμοποιεί την KMeans για να προβλέψει την ομάδα στην οποία ανήκει ο νέος φοιτητής με βάση τις επιδόσεις του στα μαθήματα. Η μέθοδος predict επιστρέφει την ετικέτα της ομάδας για τον νέο φοιτητή, η οποία αποθηκεύεται στη νέα στήλη Cluster του DataFrame new_student.
        cluster = new_student['Cluster'].iloc[0]
        # Αποθηκεύει την ετικέτα της ομάδας. Η iloc[0] εξασφαλίζει ότι παίρνουμε την μοναδική πρώτη τιμή από τη στήλη Cluster.
        
        # Εμφάνιση μηνύματος με την ομάδα του νέου φοιτητή
        messagebox.showinfo("Αποτέλεσμα", f"Ο νέος φοιτητής {first_name} {last_name} ανήκει στην ομάδα {cluster}.")
        
        # Εύρεση των πιο κοντινών φοιτητών στην ίδια ομάδα με βάση όλες τις επιδόσεις
        # Εδώ φιλτράρουμε το data για να περιλαμβάνει μόνο τους φοιτητές που ανήκουν στην ίδια ομάδα με τον νέο φοιτητή. Το αποτέλεσμα αποθηκεύεται στο DataFrame same_cluster_students.
        same_cluster_students = data[data['Cluster'] == cluster]
        
        # Υπολογισμός της ευκλείδειας απόστασης μεταξύ του νέου φοιτητή και των φοιτητών στην ίδια ομάδα. Το αποτέλεσμα αποθηκεύεται στη distances.
        distances = euclidean_distances(same_cluster_students[['math_score', 'history_score', 'physics_score', 'chemistry_score', 
                                                               'biology_score', 'english_score', 'geography_score']], 
                                        new_student[['math_score', 'history_score', 'physics_score', 
                                                     'chemistry_score', 'biology_score', 
                                                     'english_score', 'geography_score']])
        
        #Προσθέτει μια νέα στήλη Distance στο DataFrame same_cluster_students και αποθηκεύει τις αποστάσεις που υπολογίστηκαν προηγουμένως.
        same_cluster_students['Distance'] = distances
        
        # Εύρεση των 5 πιο κοντινών φοιτητών με βάση την ευκλείδεια απόσταση
        closest_students = same_cluster_students.nsmallest(5, 'Distance')
        
        # Εμφάνιση των πιο κοντινών φοιτητών με παραπλήσιες επιδόσεις
        closest_students_info = "\n".join(closest_students.apply(lambda row: f"ID: {row['id']}, Όνομα: {row['first_name']} {row['last_name']}, "
                                                                            f"Μαθηματικά: {row['math_score']}, Ιστορία: {row['history_score']}, "
                                                                            f"Φυσική: {row['physics_score']}, Χημεία: {row['chemistry_score']}, "
                                                                            f"Βιολογία: {row['biology_score']}, Αγγλικά: {row['english_score']}, "
                                                                            f"Γεωγραφία: {row['geography_score']}, Απόσταση: {row['Distance']:.2f}", axis=1))
        messagebox.showinfo("Κοντινοί Φοιτητές", f"Οι πιο κοντινοί φοιτητές με παραπλήσιες επιδόσεις:\n{closest_students_info}")
        # Χρησιμοποιώ τη μέθοδο apply του DataFrame closest_students για να εφαρμόσω την συνάρτηση lambda σε κάθε γραμμή του DataFrame.
        # Η συνάρτηση lambda δημιουργεί μια συμβολοσειρά που περιέχει τα στοιχεία κάθε φοιτητή.
        # Η μέθοδος join συνδυάζει όλες αυτές τις συμβολοσειρές σε μία, με κάθε φοιτητή να εμφανίζεται σε νέα γραμμή (\n).
        

        # Εμφανίζει ένα παράθυρο διαλόγου με ερώτηση ναι/όχι που ρωτά τον χρήστη αν θέλει να προσθέσει άλλο φοιτητή. Η απάντηση του χρήστη αποθηκεύεται στη add_another.
        add_another = messagebox.askyesno("Συνέχεια", "Θέλετε να προσθέσετε άλλο φοιτητή;")
        if not add_another: # Ελέγχει αν η απάντηση του χρήστη είναι “όχι” και διακόπτει τον βρόχο while, τερματίζοντας τη διαδικασία προσθήκης νέου φοιτητή.
            break

# Αλλιώς καλούμε τη συνάρτηση add_student για να προσθέσουμε νέου φοιτητή.
add_student()
