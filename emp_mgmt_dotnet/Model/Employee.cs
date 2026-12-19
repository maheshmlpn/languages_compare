using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

public class Employee {

    [Key]
    [DatabaseGenerated(DatabaseGeneratedOption.Identity)]
    public long Id { get; set; }

    [MaxLength(100)]
    public String? FirstName { get; set; }
    
    [MaxLength(100)]
    public String? LastName { get; set; }
    
    [MaxLength(100)]
    public String? Email { get; set; }
    
    [MaxLength(20)]
    public String? PhoneNumber { get; set; }
    
    [Required]
    public DateTime HireDate { get; set; }
    
    [MaxLength(100)]
    public String? JobTitle { get; set; }
    
    [Range(0, double.MaxValue, ErrorMessage = "Salary must be a positive value.")]
    public float Salary { get; set; }
}
