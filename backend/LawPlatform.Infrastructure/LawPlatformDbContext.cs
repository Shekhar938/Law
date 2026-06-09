using Microsoft.EntityFrameworkCore;

namespace LawPlatform.Infrastructure
{
    public class LawPlatformDbContext : DbContext
    {
        public LawPlatformDbContext(DbContextOptions<LawPlatformDbContext> options) : base(options)
        {
        }

        // DbSets will be added here (Users, Subjects, Notes, Acts, etc.)
        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);
            // Configurations
        }
    }
}
